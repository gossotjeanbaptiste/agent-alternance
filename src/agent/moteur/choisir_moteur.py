import agent
import re
from agent import moteur


def choisir_moteur(famille=None):
    """Sélectionne dans LM Studio le meilleur moteur de la famille demandée (cuda, vulkan, cpu ; par défaut d'après
    la carte graphique de ce PC). Le réglage « gpu » (autre que auto) impose la famille des cartes graphiques.
    Renvoie False si aucun moteur de cette famille n'est installé."""
    famille = moteur._famille_voulue(famille)
    gpu = famille
    if famille == "cuda":
        moteur._telecharger_cuda_recent()
    installes = moteur._moteurs_installes()
    if famille == "cuda":
        candidats = [n for n in installes if "nvidia-cuda" in n]
        cle = lambda n: (moteur._cuda(n), moteur._version(n))  # noqa: E731
    elif famille == "vulkan":
        candidats = [n for n in installes if "vulkan" in n]
        cle = moteur._version
    else:
        candidats = [n for n in installes if re.match(r"llama\.cpp-win-x86_64-avx2@", n)]
        cle = moteur._version
    if not candidats:
        agent.say(f"   ⚠️ Aucun moteur {famille} installé dans LM Studio (installe-le dans LM Studio → Runtime)")
        return False
    meilleur = max(candidats, key=cle)
    if installes.get(meilleur):
        agent.say(f"🎮 Moteur {gpu} → {meilleur} (déjà sélectionné)")
        return True
    agent.say(f"🎮 Moteur {gpu} → sélection de {meilleur}")
    agent._lms("runtime", "select", meilleur)
    if agent.CONFIG["modele"] in agent._lms("ps").stdout:  # recharger avec le nouveau moteur
        agent._lms("unload", agent.CONFIG["modele"])
    return True
