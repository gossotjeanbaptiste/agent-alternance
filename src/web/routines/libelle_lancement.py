import routines


def libelle_lancement(nom):
    """« web_20261126_134722_tout_x3_essai.txt » -> « 26/11 à 13:47 — Les deux ×3 (essai) »."""
    import re
    m = re.match(r"web_(\d{4})(\d\d)(\d\d)_(\d\d)(\d\d)\d\d_([a-z]+)(.*)\.txt$", nom)
    if not m:
        return nom
    a, mo, j, h, mi, routine, reste = m.groups()
    fois = re.search(r"_x(\d+)", reste)
    return (f"{j}/{mo} à {h}:{mi} — {routines.NOMS.get(routine, routine)}" + (f" ×{fois.group(1)}" if fois else "")
            + (" (programmée)" if "_planifiee" in reste else "") + (" (essai)" if "_essai" in reste else ""))
