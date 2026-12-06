import agent


def modele_actif():
    """Modèle du serveur choisi (clé « modele » de son entrée dans « serveurs »), sinon le réglage « modele »."""
    return agent.MODELE_SERVEUR or agent.CONFIG["modele"]
