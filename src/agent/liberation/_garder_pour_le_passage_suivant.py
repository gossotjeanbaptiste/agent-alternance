import agent


def _garder_pour_le_passage_suivant():
    """Passage d'une boucle qui n'est pas le dernier : rien n'est fermé, le suivant reprend le tout."""
    import boucle
    if not boucle.garder_ouvert():
        return False
    try:
        import tour
        lmstudio_tour = bool(tour.LMSTUDIO_OUVERT_PAR_SCRIPT)
    except ImportError:
        lmstudio_tour = False
    boucle.transmettre({"a_decharger": [list(x) for x in agent.A_DECHARGER], "tour_reveillee": agent.TOUR_REVEILLEE,
                        "lmstudio_local": agent.LMSTUDIO_LOCAL_OUVERT_PAR_SCRIPT, "lmstudio_tour": lmstudio_tour})
    agent.A_DECHARGER.clear()
    agent.say("⏭️ Modèle et LM Studio gardés ouverts pour le passage suivant")
    return True
