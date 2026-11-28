import agent


def _reprendre_boucle():
    """Reprend ce que les passages précédents d'une boucle ont laissé ouvert (à refermer par le dernier)."""
    import boucle
    etat = boucle.reprendre()
    for x in etat.get("a_decharger", []):
        if tuple(x) not in agent.A_DECHARGER:
            agent.A_DECHARGER.append(tuple(x))
    agent.TOUR_REVEILLEE = agent.TOUR_REVEILLEE or bool(etat.get("tour_reveillee"))
    agent.LMSTUDIO_LOCAL_OUVERT_PAR_SCRIPT = agent.LMSTUDIO_LOCAL_OUVERT_PAR_SCRIPT or bool(etat.get("lmstudio_local"))
    if etat.get("lmstudio_tour"):
        try:
            import tour
            tour.LMSTUDIO_OUVERT_PAR_SCRIPT = True
        except ImportError:
            pass
