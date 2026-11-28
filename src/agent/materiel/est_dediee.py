from agent import materiel


def est_dediee(nom):
    """Vrai pour une carte graphique dédiée (voir les règles en tête du fichier)."""
    n = nom.lower()
    if "nvidia" in n:
        return True
    if "amd" in n or "radeon" in n:
        return bool(materiel.DEDIEE_AMD.search(nom))
    if "intel" in n:
        return bool(materiel.DEDIEE_INTEL.search(nom))
    return False
