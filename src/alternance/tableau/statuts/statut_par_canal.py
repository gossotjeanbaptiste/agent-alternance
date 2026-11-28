from tableau import statuts


def statut_par_canal(canal):
    """Statut « Candidaté (…) » d'après le canal saisi (« La Bonne Alternance », « site », « LinkedIn »…)."""
    c = (canal or "").lower()
    if "bonne" in c or "labonnealternance" in c or "lba" in c:
        return statuts.C_LBA
    if "linkedin" in c:
        return statuts.C_LINKEDIN
    if any(m in c for m in ("formulaire", "form ", "form contact", "site", "contact", "http")):
        return statuts.C_FORMULAIRE
    return statuts.C_AUTRE
