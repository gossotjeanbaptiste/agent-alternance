import mise_a_jour


def lancer_installation(msi):
    """Lance la commande d'installation (PowerShell sans fenêtre qui survit à la fermeture de LMAgent)."""
    mise_a_jour.lancer_detache(mise_a_jour.commande_installation(msi))
