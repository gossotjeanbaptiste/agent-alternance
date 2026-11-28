import agent
import re
from agent import moteur


def _telecharger_cuda_recent():
    """Le CUDA le plus récent compatible avec ce PC (LM Studio vérifie le pilote), téléchargé s'il manque."""
    dispo = agent._lms("runtime", "get", "--list", "llama.cpp").stdout
    variantes = sorted(set(re.findall(r"llama\.cpp-win-x86_64-nvidia-cuda\d*-avx2", dispo)), key=moteur._cuda)
    if variantes:
        cible = variantes[-1]
        if not any(n.startswith(cible + "@") for n in moteur._moteurs_installes()):
            agent.say(f"   Téléchargement du moteur {cible} (CUDA {moteur._cuda(cible)})...")
            agent._lms("runtime", "get", cible, "-y", timeout=1800)
