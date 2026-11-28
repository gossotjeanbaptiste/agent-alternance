import agent


def _reprendre_boucle():
    """Reprend ce que les passages précédents d'une boucle ont laissé ouvert (à refermer par le dernier)."""
    import boucle
    etat = boucle.reprendre()
    for m in etat.get("a_decharger", []):
        if m not in agent.A_DECHARGER:
            agent.A_DECHARGER.append(m)
    agent.LMSTUDIO_OUVERT_PAR_SCRIPT = agent.LMSTUDIO_OUVERT_PAR_SCRIPT or bool(etat.get("lmstudio_local"))
