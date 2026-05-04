# services/patient_service.py
import mysql.connector
from mysql.connector import Error
from models.patient import Patient
from services.database import Database


class PatientService:

    def __init__(self):
        self.db = Database()

    def _cursor(self, dictionary=True):
        return self.db.get_cursor(dictionary=dictionary)

    # ── ADD ────────────────────────────────────────────────────────────
    def add_patient(self, patient: Patient) -> bool:
        try:
            cur = self._cursor(dictionary=False)
            cur.execute(
                """INSERT INTO patients
                       (patient_id, name, gender, address, phone, age,
                        blood_pressure, complexion, thermal_type, miasm,
                        medical_history, mental_symptoms, body_issues,
                        modalities, aggravation, amelioration)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (patient.patient_id, patient.name, patient.gender,
                 patient.address, patient.phone, patient.age,
                 patient.blood_pressure, patient.complexion,
                 patient.thermal_type, patient.miasm,
                 patient.medical_history, patient.mental_symptoms,
                 patient.body_issues, patient.modalities,
                 patient.aggravation, patient.amelioration)
            )
            cur.execute(
                "INSERT INTO patient_visits (patient_id) VALUES (%s)",
                (patient.patient_id,)
            )
            self.db.commit()
            cur.close()
            print(f"Patient saved: {patient.patient_id}")
            return True
        except Error as e:
            print(f"add_patient error: {e}")
            self.db.rollback()
            return False

    # ── UPDATE ─────────────────────────────────────────────────────────
    def update_patient(self, patient: Patient) -> bool:
        try:
            cur = self._cursor(dictionary=False)
            cur.execute(
                """UPDATE patients SET
                       name=%s, gender=%s, address=%s, phone=%s, age=%s,
                       blood_pressure=%s, complexion=%s, thermal_type=%s,
                       miasm=%s, medical_history=%s, mental_symptoms=%s,
                       body_issues=%s, modalities=%s,
                       aggravation=%s, amelioration=%s
                   WHERE patient_id=%s""",
                (patient.name, patient.gender, patient.address,
                 patient.phone, patient.age, patient.blood_pressure,
                 patient.complexion, patient.thermal_type, patient.miasm,
                 patient.medical_history, patient.mental_symptoms,
                 patient.body_issues, patient.modalities,
                 patient.aggravation, patient.amelioration,
                 patient.patient_id)
            )
            cur.execute(
                "INSERT INTO patient_visits (patient_id) VALUES (%s)",
                (patient.patient_id,)
            )
            self.db.commit()
            cur.close()
            return True
        except Error as e:
            print(f"update_patient error: {e}")
            self.db.rollback()
            return False

    # ── GET ALL ────────────────────────────────────────────────────────
    def get_all_patients(self) -> list:
        try:
            cur = self._cursor(dictionary=True)
            cur.execute("SELECT * FROM patients ORDER BY id DESC")
            rows = cur.fetchall()
            cur.close()
            return [self._to_patient(r) for r in rows]
        except Error as e:
            print(f"get_all_patients error: {e}")
            return []

    # ── GET ONE ────────────────────────────────────────────────────────
    def get_patient(self, patient_id: str):
        try:
            cur = self._cursor(dictionary=True)
            cur.execute(
                "SELECT * FROM patients WHERE patient_id=%s", (patient_id,)
            )
            row = cur.fetchone()
            cur.close()
            return self._to_patient(row) if row else None
        except Error as e:
            print(f"get_patient error: {e}")
            return None

    # ── DELETE ─────────────────────────────────────────────────────────
    def delete_patient(self, patient_id: str) -> bool:
        try:
            cur = self._cursor(dictionary=False)
            cur.execute(
                "DELETE FROM patient_visits WHERE patient_id=%s",
                (patient_id,)
            )
            cur.execute(
                "DELETE FROM patients WHERE patient_id=%s", (patient_id,)
            )
            deleted = cur.rowcount > 0
            self.db.commit()
            cur.close()
            return deleted
        except Error as e:
            print(f"delete_patient error: {e}")
            self.db.rollback()
            return False

    # ── VISITS ─────────────────────────────────────────────────────────
    def get_visits(self, patient_id: str) -> list:
        try:
            cur = self._cursor(dictionary=True)
            cur.execute(
                """SELECT visit_date FROM patient_visits
                   WHERE patient_id=%s ORDER BY visit_date DESC""",
                (patient_id,)
            )
            rows = cur.fetchall()
            cur.close()
            return rows
        except Error as e:
            print(f"get_visits error: {e}")
            return []

    # ── HELPER ─────────────────────────────────────────────────────────
    @staticmethod
    def _to_patient(row: dict) -> Patient:
        return Patient(
            patient_id       = row['patient_id'],
            name             = row['name'],
            gender           = row.get('gender'),
            address          = row.get('address'),
            phone            = row.get('phone'),
            age              = row.get('age'),
            blood_pressure   = row.get('blood_pressure'),
            complexion       = row.get('complexion'),
            thermal_type     = row.get('thermal_type'),
            miasm            = row.get('miasm'),
            medical_history  = row.get('medical_history'),
            mental_symptoms  = row.get('mental_symptoms'),
            body_issues      = row.get('body_issues'),
            modalities       = row.get('modalities'),
            aggravation      = row.get('aggravation'),
            amelioration     = row.get('amelioration'),
            created_at       = str(row['created_at']) if row.get('created_at') else None,
        )