# services/constitution.py
"""
Constitutional remedy compatibility map.
Based on Kent's Materia Medica and Clarke's Dictionary.

Structure:
  THERMAL_MAP   : thermal_type -> set of compatible abbreviations
  MIASM_MAP     : miasm        -> set of compatible abbreviations
  COMPLEXION_MAP: complexion   -> set of compatible abbreviations

A remedy passes the constitutional filter only if it appears in
EVERY non-None factor's compatible set.
If a remedy has no constitutional data it is KEPT (benefit of doubt).
"""

# ── Thermal ────────────────────────────────────────────────────────────────────
# HOT = patient feels too warm, aggravated by heat, wants open air/cold
# COLD = patient feels chilly, aggravated by cold, wants warmth
THERMAL_MAP = {
    "HOT": {
        # Classic HOT remedies (Kent Materia Medica)
        "sulph.", "puls.", "apis.", "iod.", "nat-m.", "fl-ac.", "iodum.",
        "sec.", "led.", "verat-v.", "arg-n.", "lyc.",
        "lil-t.", "sabad.", "sang.", "acon.", "bry.", "cham.",
        "op.", "stram.", "gels.", "glon.", "bell.", "ferr.",
        "ferr-p.", "kali-i.", "nat-s.", "sec.", "spig.",
        "thuj.", "ambr.", "croc.", "guaj.", "meny.",
        # Also accept unspecified
    },
    "COLD": {
        # Classic COLD remedies
        "ars.", "nux-v.", "sil.", "calc.", "lyc.", "hep.",
        "kali-c.", "kali-ar.", "bar-c.", "con.", "graph.",
        "nat-m.", "sep.", "psor.", "merc.", "zinc.", "caust.",
        "mag-c.", "mag-m.", "colch.", "carb-an.", "carb-v.",
        "camph.", "chin.", "dig.", "caps.", "dulc.",
        "hyos.", "ign.", "ip.", "kali-bi.", "lach.",
        "mosch.", "mur-ac.", "nit-ac.", "nux-m.", "oleand.",
        "petr.", "phos.", "plat.", "plb.", "puls.",
        "rhus-t.", "ruta.", "sabin.", "stann.", "staph.",
        "stront.", "sul-ac.", "tarent.", "thuj.", "verat.",
        "viol-t.", "visc.", "arn.", "anac.", "aur.",
        "berb.", "bov.", "canth.", "cocc.", "coloc.",
        "cupr.", "ferr.", "gels.", "hell.", "kali-n.",
        "kreos.", "led.", "mag-p.", "mang.", "mez.",
        "nat-c.", "nat-s.", "nicc.", "op.", "par.",
        "ran-b.", "sars.", "sec.", "seneg.", "spig.",
    },
}

# Remedies that work for BOTH thermal types (constitutional polychrests)
THERMAL_NEUTRAL = {
    "lyc.", "sep.", "nat-m.", "phos.", "merc.", "bell.",
    "ign.", "arg-n.", "puls.", "cham.", "bry.", "acon.",
    "ferr.", "gels.", "op.", "stram.", "verat.", "spig.",
    "led.", "sec.", "thuj.", "psor.", "med.", "tub.",
}

# ── Miasm ──────────────────────────────────────────────────────────────────────
# Based on Hahnemann's chronic disease theory as developed in Kent's lectures
MIASM_MAP = {
    "Psora": {
        # Psoric: functional disorders, deficiency, itching, skin, anxiety
        "sulph.", "calc.", "lyc.", "psor.", "graph.", "nat-m.",
        "sil.", "bar-c.", "hep.", "kali-c.", "carb-v.", "carb-an.",
        "ars.", "phos.", "sep.", "ign.", "nux-v.", "bry.",
        "bell.", "cham.", "caust.", "con.", "dulc.", "ferr.",
        "mag-c.", "mag-m.", "mur-ac.", "nat-c.", "nit-ac.", "petr.",
        "puls.", "rhus-t.", "sabad.", "sars.", "spig.", "stann.",
        "staph.", "zinc.", "acon.", "alum.", "ambr.", "anac.",
        "ant-c.", "arg-n.", "arn.", "asar.", "aur.", "berb.",
        "bov.", "canth.", "caps.", "chin.", "cina.", "clem.",
        "cocc.", "coff.", "colch.", "coloc.", "croc.", "cupr.",
        "cycl.", "dig.", "dros.", "euphr.", "guaj.", "hell.",
        "hyos.", "iod.", "ip.", "kreos.", "lach.", "laur.",
        "led.", "lyss.", "mag-p.", "mang.", "meny.", "merc.",
        "mez.", "mosch.", "mur-ac.", "nat-s.", "nicc.", "nux-m.",
        "oleand.", "op.", "par.", "plat.", "plb.", "psor.",
        "ran-b.", "ruta.", "sabin.", "samb.", "sang.", "sec.",
        "selen.", "seneg.", "stront.", "sul-ac.", "tab.", "tarent.",
        "thuj.", "valer.", "verat.", "verb.", "viol-t.", "visc.",
    },
    "Sycosis": {
        # Sycotic: excess, overgrowth, warts, pelvic disorders, catarrh
        "thuj.", "nat-s.", "med.", "nit-ac.", "staph.", "caust.",
        "arg-n.", "cinn.", "cop.", "dulc.", "ferr.", "graph.",
        "kali-s.", "lyc.", "merc.", "merc-c.", "mur-ac.",
        "nat-m.", "ol-an.", "petros.", "puls.", "rhus-t.",
        "sabin.", "sep.", "sil.", "spig.", "stann.", "sulph.",
        "zinc.", "anan.", "ant-t.", "apis.", "bov.", "calc.",
        "canth.", "caps.", "clem.", "cocc.", "colch.", "con.",
        "cycl.", "dig.", "dros.", "euph.", "hell.", "hep.",
        "hyos.", "ign.", "kali-bi.", "kali-c.", "kali-n.",
        "led.", "mag-c.", "mag-m.", "mang.", "meny.", "mez.",
        "nat-c.", "nit-ac.", "nux-m.", "nux-v.", "oleand.",
        "op.", "petr.", "phos.", "plat.", "plb.", "ran-b.",
        "ruta.", "sabad.", "samb.", "sars.", "sec.", "selen.",
        "seneg.", "spong.", "squil.", "stront.", "sul-ac.",
        "tab.", "tarent.", "thuj.", "valer.", "verat.", "verb.",
    },
    "Syphilis": {
        # Syphilitic: destruction, ulceration, bone pains, night aggravation
        "merc.", "syph.", "aur.", "nit-ac.", "kali-i.", "kali-bi.",
        "kali-c.", "lach.", "lyc.", "nat-m.", "phyt.", "still.",
        "asaf.", "bell.", "calc.", "carb-an.", "carb-v.", "caust.",
        "cinnb.", "clem.", "con.", "copaiv.", "cor-r.", "crot-h.",
        "dros.", "euph.", "fl-ac.", "graph.", "guaj.", "hep.",
        "ign.", "iod.", "ip.", "kali-s.", "led.", "lyss.",
        "mag-c.", "merc-c.", "mez.", "mur-ac.", "nat-c.",
        "nat-s.", "nux-v.", "ol-an.", "petros.", "phos.",
        "plb.", "psor.", "rhus-t.", "ruta.", "sabin.", "sars.",
        "sep.", "sil.", "spig.", "stann.", "staph.", "stront.",
        "sul-ac.", "tab.", "thuj.", "verat.", "zinc.",
    },
    "Tubercular": {
        # Tubercular (Koch's miasm): respiratory, glands, emaciation, travel desire
        "tub.", "calc-p.", "phos.", "ars-i.", "bac.", "dros.",
        "iod.", "kali-c.", "lyc.", "nat-m.", "puls.", "sil.",
        "sulph.", "acon.", "arn.", "bell.", "bry.", "calc.",
        "carb-v.", "caust.", "chin.", "cina.", "con.", "ferr.",
        "graph.", "hep.", "hyos.", "ign.", "ip.", "kali-bi.",
        "kreos.", "lach.", "merc.", "mez.", "nat-c.", "nat-s.",
        "nit-ac.", "nux-v.", "op.", "petr.", "plat.", "plb.",
        "psor.", "ran-b.", "rhus-t.", "sabin.", "sang.", "sec.",
        "seneg.", "sep.", "spong.", "stann.", "staph.", "stram.",
        "sul-ac.", "tab.", "tarent.", "thuj.", "verat.", "zinc.",
    },
}

# ── Complexion ─────────────────────────────────────────────────────────────────
COMPLEXION_MAP = {
    "Fair": {
        # Fair/blonde/blue-eyed: Calc, Sil, Phos, Bar-c types
        "calc.", "sil.", "phos.", "bar-c.", "calc-p.", "calc-f.",
        "graph.", "nat-m.", "puls.", "sep.", "lyc.", "ign.",
        "ferr.", "ferr-p.", "chin.", "carb-an.", "carb-v.",
        "caust.", "con.", "dulc.", "mag-c.", "mag-m.",
        "nat-c.", "nat-s.", "nit-ac.", "petr.", "psor.",
        "rhus-t.", "sabad.", "sars.", "sil.", "stann.",
        "staph.", "zinc.", "acon.", "alum.", "ambr.", "anac.",
        "ant-c.", "arn.", "bov.", "caps.", "cocc.", "coff.",
        "colch.", "dig.", "euphr.", "hell.", "hep.", "hyos.",
        "ip.", "kali-bi.", "kali-c.", "kreos.", "led.", "mez.",
        "mur-ac.", "nux-m.", "oleand.", "plat.", "plb.",
        "ran-b.", "ruta.", "samb.", "sec.", "selen.", "spig.",
        "spong.", "squil.", "stront.", "sul-ac.", "valer.",
        "verb.", "viol-t.", "visc.",
    },
    "Pale": {
        # Pale/anaemic/chlorotic types
        "calc.", "sil.", "phos.", "ferr.", "ferr-p.", "chin.",
        "carb-v.", "carb-an.", "nat-m.", "puls.", "sep.", "lyc.",
        "ars.", "graph.", "ign.", "kali-c.", "nit-ac.", "sulph.",
        "zinc.", "alum.", "ambr.", "anac.", "ant-c.", "arn.",
        "bar-c.", "bov.", "caps.", "caust.", "cocc.", "coff.",
        "colch.", "con.", "cupr.", "dig.", "dulc.", "euphr.",
        "gels.", "graph.", "hell.", "hep.", "hyos.", "ip.",
        "kali-bi.", "kreos.", "led.", "mag-c.", "mag-m.",
        "mang.", "merc.", "mez.", "mur-ac.", "nat-c.", "nat-s.",
        "nux-m.", "nux-v.", "oleand.", "op.", "petr.", "plat.",
        "plb.", "psor.", "ran-b.", "rhus-t.", "ruta.", "sabin.",
        "samb.", "sars.", "sec.", "selen.", "seneg.", "spig.",
        "stann.", "staph.", "stront.", "sul-ac.", "tab.",
        "thuj.", "verat.", "viol-t.",
    },
    "Dark": {
        # Dark/brunette/black hair: Nux-v, Lyc, Nat-m, Bry types
        "nux-v.", "lyc.", "nat-m.", "bry.", "ars.", "lach.",
        "merc.", "sep.", "thuj.", "coloc.", "cocc.", "graph.",
        "iod.", "kali-bi.", "kali-c.", "kali-i.", "mag-c.",
        "nat-c.", "nat-s.", "nit-ac.", "op.", "petr.", "phos.",
        "plat.", "plb.", "psor.", "rhus-t.", "ruta.", "sabin.",
        "sang.", "sars.", "sulph.", "tarent.", "verat.", "zinc.",
        "acon.", "alum.", "ambr.", "anac.", "ant-c.", "arg-n.",
        "arn.", "aur.", "berb.", "bov.", "canth.", "caps.",
        "carb-an.", "carb-v.", "caust.", "cham.", "chel.", "chin.",
        "cina.", "clem.", "coff.", "colch.", "con.", "croc.",
        "cupr.", "cycl.", "dig.", "dros.", "dulc.", "ferr.",
        "gels.", "guaj.", "hell.", "hep.", "hyos.", "ign.",
        "ip.", "kreos.", "laur.", "led.", "mag-m.", "mang.",
        "meny.", "mez.", "mosch.", "mur-ac.", "nat-c.", "nicc.",
        "nux-m.", "oleand.", "par.", "phos-ac.", "ran-b.",
        "sec.", "selen.", "seneg.", "spig.", "stann.", "staph.",
        "stront.", "sul-ac.", "tab.", "thuj.", "valer.",
    },
    "Olive": {
        # Olive/Mediterranean: similar to Dark profile
        "nux-v.", "lyc.", "nat-m.", "bry.", "ars.", "lach.",
        "merc.", "sep.", "thuj.", "sulph.", "kali-c.", "graph.",
        "nat-c.", "nat-s.", "nit-ac.", "phos.", "rhus-t.",
        "zinc.", "coloc.", "iod.", "op.", "petr.", "plat.",
        "psor.", "sabin.", "sars.", "verat.", "acon.", "alum.",
        "arg-n.", "aur.", "berb.", "canth.", "carb-an.",
        "carb-v.", "caust.", "cham.", "chel.", "chin.", "coff.",
        "colch.", "con.", "cupr.", "dig.", "dulc.", "ferr.",
        "gels.", "hell.", "hep.", "hyos.", "ign.", "ip.",
        "kreos.", "led.", "mag-m.", "mez.", "mur-ac.",
    },
    "Ruddy": {
        # Ruddy/florid/plethoric: Bell, Sulph, Ferr, Op types
        "bell.", "sulph.", "ferr.", "ferr-p.", "op.", "glon.",
        "acon.", "bry.", "cact.", "calc.", "carb-v.", "chin.",
        "croc.", "gels.", "hyos.", "lach.", "lyc.", "merc.",
        "nat-m.", "nux-v.", "phos.", "plat.", "puls.", "sep.",
        "spig.", "stram.", "verat.", "zinc.", "ars.", "aur.",
        "bar-c.", "canth.", "caps.", "caust.", "cham.", "chel.",
        "cocc.", "coloc.", "con.", "cupr.", "dig.", "dulc.",
        "graph.", "hell.", "hep.", "ign.", "iod.", "ip.",
        "kali-bi.", "kali-c.", "kreos.", "led.", "mag-c.",
        "mag-m.", "mang.", "mez.", "mur-ac.", "nat-c.",
        "nat-s.", "nit-ac.", "oleand.", "petr.", "psor.",
        "rhus-t.", "ruta.", "sabin.", "sars.", "sec.", "selen.",
        "seneg.", "sil.", "spong.", "stann.", "staph.",
        "stront.", "sul-ac.", "tab.", "tarent.", "thuj.",
        "valer.", "viol-t.",
    },
    "Medium": None,  # No restriction for medium complexion
}

# Remedies with NO constitutional restriction — always pass filter
UNIVERSAL_REMEDIES = {
    "acon.", "arn.", "bell.", "bry.", "cham.", "coff.",
    "gels.", "glon.", "ign.", "ip.", "op.", "puls.",
    "rhus-t.", "sulph.", "nux-v.", "lach.", "lyc.",
    "sep.", "phos.", "calc.", "nat-m.", "sil.", "ars.",
    "merc.", "psor.", "med.", "tub.", "syph.",
}


def get_constitutional_filter(thermal: str = None,
                               miasm: str = None,
                               complexion: str = None) -> set | None:
    """
    Returns a set of lowercase abbreviations that are COMPATIBLE
    with the given constitutional profile.

    Returns None if no filters are active (all remedies pass).
    A remedy passes if:
      1. It is in UNIVERSAL_REMEDIES, OR
      2. It satisfies ALL active constitutional factors
    """
    active_filters = []

    if thermal and thermal in THERMAL_MAP:
        thermal_set = THERMAL_MAP[thermal] | THERMAL_NEUTRAL
        active_filters.append(thermal_set)

    if miasm and miasm in MIASM_MAP:
        active_filters.append(MIASM_MAP[miasm])

    if complexion and complexion in COMPLEXION_MAP:
        cset = COMPLEXION_MAP.get(complexion)
        if cset:  # None means no restriction (Medium)
            active_filters.append(cset)

    if not active_filters:
        return None  # No filtering

    # Intersection of all active filters + universal remedies always pass
    combined = active_filters[0]
    for s in active_filters[1:]:
        combined = combined & s  # must match ALL factors

    return combined | UNIVERSAL_REMEDIES


def constitution_label(thermal=None, miasm=None, complexion=None) -> str:
    """Human-readable label for the active constitutional profile."""
    parts = []
    if thermal:
        parts.append(f"Thermal: {thermal}")
    if miasm:
        parts.append(f"Miasm: {miasm}")
    if complexion:
        parts.append(f"Complexion: {complexion}")
    return "  |  ".join(parts) if parts else "No constitutional filter"