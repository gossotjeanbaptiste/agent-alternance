import reglages


def valeur(chemin):
    """Réglage de la routine (config_alternance.json), ou sa valeur par défaut."""
    import commun
    return reglages.lire_chemin(commun.CFG, chemin, reglages.PAR_CHEMIN[(reglages.A, chemin)]["defaut"])
