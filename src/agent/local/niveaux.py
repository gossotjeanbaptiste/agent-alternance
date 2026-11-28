import agent
from agent import local


def niveaux():
    """[(niveau, nom pour le journal)] présents sur ce PC, dans l'ordre réglé."""
    res = []
    for niveau in agent.CONFIG.get("ordre_ce_pc") or local.ORDRE:
        if niveau == "carte_dediee" and (carte := agent.carte_dediee()):
            res.append((niveau, f"ce PC (carte graphique {carte})"))
        elif niveau == "npu" and agent.npu_intel():
            res.append((niveau, "ce PC (NPU Intel)"))
        elif niveau == "carte_integree" and agent.carte_integree():
            res.append((niveau, "ce PC (carte graphique du processeur)"))
        elif niveau == "processeur":
            res.append((niveau, "ce PC (processeur)"))
        elif niveau not in local.ORDRE:
            agent.say(f"   ⚠️ « {niveau} » inconnu dans le réglage ordre_ce_pc (attendus : {', '.join(local.ORDRE)})")
    return res
