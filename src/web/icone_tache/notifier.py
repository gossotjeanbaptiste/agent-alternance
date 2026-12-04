import icone_tache


def notifier(titre, texte):
    """Notification Windows envoyée par l'icône près de l'horloge : bannière, puis gardée dans le centre de
    notifications (aucune autorisation du navigateur, aucun onglet nécessaire). False si l'icône n'est pas là."""
    icone = icone_tache.ICONE["objet"]
    if icone is None:
        return False
    try:
        icone.notify(texte, titre)
        return True
    except Exception:
        return False
