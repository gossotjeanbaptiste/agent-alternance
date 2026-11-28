import agent


def a_decharger_local():
    """Modèle chargé dans LM Studio de ce PC, tel que liberation/ le décharge à la fin."""
    return ("local", "ce PC", None, agent.CONFIG["modele"])
