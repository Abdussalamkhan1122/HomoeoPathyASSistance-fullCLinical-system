# services/remedy_service.py
from services.database import Database
from services.constitution import get_constitutional_filter, constitution_label, UNIVERSAL_REMEDIES


class RemedyService:

    def __init__(self):
        self.db = Database()

    def match_remedies(self, symptoms: list,
                       thermal_type: str = None,
                       miasm: str = None,
                       complexion: str = None,
                       top_n: int = 20) -> dict:
        """
        Returns a dict with two sorted lists:
          {
            'constitutional': [...],  # remedies matching patient profile — shown FIRST
            'symptomatic':    [...],  # remaining remedies by symptom score only
          }
        Each item: (name, abbreviation, percentage, color, grade, const_label)
        """
        if not symptoms:
            return {'constitutional': [], 'symptomatic': []}

        cursor = self.db.get_cursor()
        rubric_scores = {}

        # ── Step 1: score rubrics ──────────────────────────────────────
        for symptom in symptoms:
            cursor.execute(
                """SELECT id, level,
                          MATCH(path) AGAINST (%s IN NATURAL LANGUAGE MODE) AS relevance
                   FROM rubrics
                   WHERE MATCH(path) AGAINST (%s IN NATURAL LANGUAGE MODE)
                   ORDER BY relevance DESC
                   LIMIT 200""",
                (symptom, symptom)
            )
            for row in cursor.fetchall():
                weight = (row['relevance'] or 0) * (1 + (row['level'] or 0) * 0.1)
                rid = row['id']
                rubric_scores[rid] = rubric_scores.get(rid, 0) + weight

        if not rubric_scores:
            cursor.close()
            return {'constitutional': [], 'symptomatic': []}

        # ── Step 2: aggregate remedy scores with grade multiplier ──────
        ids = list(rubric_scores.keys())
        placeholders = ','.join(['%s'] * len(ids))
        cursor.execute(
            f"""SELECT rr.rubric_id, rr.remedy_id, rr.grade,
                       r.abbreviation, r.name
                FROM rubric_remedy rr
                JOIN remedies r ON rr.remedy_id = r.id
                WHERE rr.rubric_id IN ({placeholders})""",
            ids
        )

        remedy_scores    = {}
        remedy_info      = {}
        remedy_max_grade = {}

        for row in cursor.fetchall():
            rid   = row['remedy_id']
            grade = row['grade'] or 1
            score = rubric_scores.get(row['rubric_id'], 0) * grade
            remedy_scores[rid] = remedy_scores.get(rid, 0) + score
            remedy_info[rid]   = (
                row['abbreviation'],
                row['name'] or row['abbreviation']
            )
            if rid not in remedy_max_grade or grade > remedy_max_grade[rid]:
                remedy_max_grade[rid] = grade

        if not remedy_scores:
            cursor.close()
            return {'constitutional': [], 'symptomatic': []}

        # ── Step 3: build constitutional allowed set ───────────────────
        allowed = get_constitutional_filter(
            thermal=thermal_type,
            miasm=miasm,
            complexion=complexion
        )

        cursor.close()

        # ── Step 4: rank ALL remedies by score ─────────────────────────
        sorted_all = sorted(
            remedy_scores.items(), key=lambda x: x[1], reverse=True
        )
        if not sorted_all:
            return {'constitutional': [], 'symptomatic': []}

        max_score = sorted_all[0][1]

        constitutional = []
        symptomatic    = []

        for rem_id, score in sorted_all:
            if rem_id not in remedy_info:
                continue
            abbr, name  = remedy_info[rem_id]
            max_grade   = remedy_max_grade.get(rem_id, 1)
            pct         = (score / max_score) * 100
            color       = ("green"  if pct >= 70 else
                           "yellow" if pct >= 40 else "red")

            # Determine constitutional match
            # Use lowercase for all comparisons - DB has Title-case abbrs
            abbr_lower = abbr.lower().strip()
            if allowed is None:
                const_label = "No filter"
                is_constitutional = True
            elif abbr_lower in UNIVERSAL_REMEDIES:
                const_label = "✔ Universal"
                is_constitutional = True
            elif abbr_lower in allowed:
                const_label = "✔ Constitutional"
                is_constitutional = True
            else:
                const_label = "✗ Not matching"
                is_constitutional = False

            entry = (name, abbr, pct, color, max_grade, const_label)

            if is_constitutional:
                constitutional.append(entry)
            else:
                symptomatic.append(entry)

        # ── Step 5: Sort by constitution strength, not percentage ────
        # Primary sort: Kent grade (3 > 2 > 1)
        # Secondary sort: constitution label (Constitutional > Universal > No filter)
        # Tertiary sort: match percentage (descending)

        def _const_rank(entry):
            name, abbr, pct, color, grade, const_label = entry
            # Constitutional label priority
            if 'Constitutional' in const_label:
                label_rank = 0
            elif 'Universal' in const_label:
                label_rank = 1
            elif 'No filter' in const_label:
                label_rank = 0  # treat as constitutional when no filter
            else:
                label_rank = 2
            # Grade descending (negate for ascending sort)
            return (label_rank, -grade, -pct)

        constitutional.sort(key=_const_rank)
        symptomatic.sort(key=_const_rank)

        return {
            'constitutional': constitutional[:top_n],
            'symptomatic':    symptomatic[:top_n],
        }

    def get_all_remedies(self) -> list:
        cursor = self.db.get_cursor()
        cursor.execute(
            """SELECT abbreviation,
                      CASE WHEN name IS NOT NULL AND name != abbreviation
                           THEN name ELSE abbreviation END AS name
               FROM remedies ORDER BY abbreviation"""
        )
        rows = cursor.fetchall()
        cursor.close()
        return rows

    def get_relations(self, abbreviation: str) -> dict:
        """
        Returns all relationships for a remedy from Kent's Materia Medica.
        Handles both Title-case (Ars.) and lowercase (ars.) abbreviations.
        """
        result = {
            'complementary': [],
            'antidote':      [],
            'inimical':      [],
            'follows_well':  [],
        }
        try:
            cursor = self.db.get_cursor()
            # Search by both original case and lowercase
            cursor.execute(
                """SELECT rr.related_abbr, rr.relation_type, rr.notes,
                          COALESCE(r.name, rr.related_abbr) AS full_name
                   FROM remedy_relations rr
                   LEFT JOIN remedies r ON LOWER(r.abbreviation) = LOWER(rr.related_abbr)
                   WHERE LOWER(rr.remedy_abbr) = LOWER(%s)
                   ORDER BY rr.relation_type, rr.related_abbr""",
                (abbreviation,)
            )
            for row in cursor.fetchall():
                rtype = row['relation_type']
                if rtype in result:
                    result[rtype].append((
                        row['related_abbr'],
                        row['full_name'],
                        row['notes'] or ''
                    ))
            cursor.close()
        except Exception as e:
            print(f"get_relations error: {e}")
        return result

    def get_diseases(self) -> list:
        """Return all disease categories."""
        try:
            cursor = self.db.get_cursor()
            cursor.execute(
                """SELECT DISTINCT category, disease_name
                   FROM disease_remedies
                   ORDER BY category, disease_name"""
            )
            rows = cursor.fetchall()
            cursor.close()
            return rows
        except Exception as e:
            print(f"get_diseases error: {e}")
            return []

    def get_disease_remedies(self, disease_name: str) -> list:
        """Return remedies for a specific disease, ordered by priority."""
        try:
            cursor = self.db.get_cursor()
            cursor.execute(
                """SELECT dr.remedy_abbr, dr.priority, dr.symptoms,
                          dr.modalities, dr.notes,
                          COALESCE(r.name, dr.remedy_abbr) as full_name
                   FROM disease_remedies dr
                   LEFT JOIN remedies r 
                       ON LOWER(r.abbreviation) = LOWER(dr.remedy_abbr)
                   WHERE LOWER(dr.disease_name) = LOWER(%s)
                   ORDER BY dr.priority, dr.remedy_abbr""",
                (disease_name,)
            )
            rows = cursor.fetchall()
            cursor.close()
            return rows
        except Exception as e:
            print(f"get_disease_remedies error: {e}")
            return []

    def search_disease(self, query: str) -> list:
        """Search diseases by name."""
        try:
            cursor = self.db.get_cursor()
            like = f"%{query}%"
            cursor.execute(
                """SELECT DISTINCT disease_name, category
                   FROM disease_remedies
                   WHERE disease_name LIKE %s OR category LIKE %s
                   ORDER BY disease_name""",
                (like, like)
            )
            rows = cursor.fetchall()
            cursor.close()
            return rows
        except Exception as e:
            print(f"search_disease error: {e}")
            return []

    def _placeholder_get_relations(self):
        pass
    
    def get_rubrics_for_remedy(self, abbreviation: str, limit=100) -> list:
        cursor = self.db.get_cursor()
        cursor.execute(
            """SELECT r.path, rr.grade
               FROM rubrics r
               JOIN rubric_remedy rr ON r.id = rr.rubric_id
               JOIN remedies rem ON rr.remedy_id = rem.id
               WHERE rem.abbreviation = %s
               ORDER BY rr.grade DESC, r.path ASC
               LIMIT %s""",
            (abbreviation, limit)
        )
        rows = cursor.fetchall()
        cursor.close()
        return rows