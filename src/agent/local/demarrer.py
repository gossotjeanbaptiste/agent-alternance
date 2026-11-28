import agent
from agent import local


def demarrer(niveau):
    """URL du serveur prêt pour ce niveau, ou None (on passe au suivant)."""
    agent.MOTEUR = "openvino" if niveau == "npu" else "lmstudio"
    if niveau == "npu":
        return agent.npu.demarrer()
    return local._lmstudio(niveau)
