import emplacements


def donnees():
    """Données de la routine (config, profil, contre-prompt, tableau, réponses, refus, compte de l'interface)."""
    return emplacements.SOURCE / "alternance" / "donnees" if emplacements.DEPUIS_LE_CODE else emplacements.BASE / "donnees"
