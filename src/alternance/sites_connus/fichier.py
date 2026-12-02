import sites_connus


def fichier():
    """Chemin du fichier des sites déjà fouillés (dossier des données, lu au moment de l'appel)."""
    return sites_connus.donnees.chemin(sites_connus.NOM)
