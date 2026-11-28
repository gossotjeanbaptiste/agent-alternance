import agent


def _garder_pour_le_passage_suivant():
    """Passage d'une boucle qui n'est pas le dernier : rien n'est fermé, le suivant reprend le tout."""
    import boucle
    if not boucle.garder_ouvert():
        return False
    boucle.transmettre({"a_decharger": list(agent.A_DECHARGER), "lmstudio_local": agent.LMSTUDIO_OUVERT_PAR_SCRIPT})
    agent.A_DECHARGER.clear()
    agent.say("⏭️ Modèle et LM Studio gardés ouverts pour le passage suivant")
    return True
