import donnees as donnees_paquet


def chemin(nom, alternance=None, donnees=None):
    """Chemin d'un fichier personnel : alternance/donnees/<nom>, ou l'ancien emplacement s'il n'a pas pu être déplacé."""
    if donnees_paquet.AUTRE and alternance is None:
        return donnees_paquet.DONNEES / nom
    alternance, donnees = alternance or donnees_paquet.ALTERNANCE, donnees or donnees_paquet.DONNEES
    nouveau, ancien = donnees / nom, alternance / nom
    return ancien if (ancien.exists() and not nouveau.exists()) else nouveau
