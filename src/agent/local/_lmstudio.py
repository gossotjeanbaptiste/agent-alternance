import agent
from agent import local


def _lmstudio(niveau):
    """LM Studio de ce PC avec le moteur du niveau ; le modèle chargé entièrement sur la carte graphique, ou
    entièrement sur le processeur."""
    c = {**agent.CONFIG, "modele": agent.modele_actif()}
    url = agent._lmstudio_demarre()
    if not url or not agent.choisir_moteur(local.famille(niveau)):
        return None
    if c["modele"] in agent._lms("ps").stdout:
        return url
    gpu = "off" if niveau == "processeur" else "max"
    agent.say(f"   Chargement de {c['modele']} ({'processeur' if gpu == 'off' else 'carte graphique'})...")
    r = agent._lms("load", c["modele"], "--context-length", str(c["contexte"]), "--gpu", gpu, "-y")
    if r.returncode or c["modele"] not in agent._lms("ps").stdout:
        detail = ((r.stderr or r.stdout or "").strip().splitlines() or ["?"])[-1]
        agent.say(f"   ⚠️ Chargement impossible ({detail[:200]}) : on passe au suivant")
        return None
    if c.get("decharger_a_la_fin", True):
        agent.A_DECHARGER.append(agent.a_decharger_local())
    return url
