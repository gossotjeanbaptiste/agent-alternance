import agent


def a_decharger_local():
    """Modèle chargé dans LM Studio, tel que liberation/ le décharge à la fin."""
    return agent.CONFIG["modele"]
