import re


def siret_de(*textes):
    """SIRET (14 chiffres) noté dans les notes ou les infos d'une ligne, ou ""."""
    for t in textes:
        if m := re.search(r"SIRET\s*:?\s*(\d{14})", str(t or "")):
            return m.group(1)
    return ""
