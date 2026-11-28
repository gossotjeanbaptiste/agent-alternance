import agent
from agent import serveur


def _lmstudio_demarre():
    """URL du serveur LM Studio de CE PC (appli ouverte en arrière-plan et serveur démarré si besoin), ou None."""
    candidates = [f"http://localhost:{p}/v1" for p in (1234, 1235)]
    url = next((u for u in candidates if agent._reachable(u)), None)
    if url:
        return url
    if not agent.LMS.exists():
        agent.say("   LM Studio absent de ce PC : on passe au suivant")
        return None
    if not agent._lmstudio_local_ouvert() and agent.CONFIG.get("fermer_lmstudio_apres", True):
        agent.LMSTUDIO_LOCAL_OUVERT_PAR_SCRIPT = True  # « lms server start » va l'ouvrir : on le refermera
    agent.say("Démarrage du serveur LM Studio local...")
    agent._lms("server", "start")
    serveur.time.sleep(3)
    return next((u for u in candidates if agent._reachable(u)), None)
