def lire_chemin(donnees, chemin, defaut=None):
    """Valeur d'un chemin « a.b.c » dans un dictionnaire, ou defaut si absent."""
    for cle in chemin.split("."):
        if not isinstance(donnees, dict) or cle not in donnees:
            return defaut
        donnees = donnees[cle]
    return donnees
