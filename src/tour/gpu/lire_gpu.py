import subprocess
import tour
from tour import gpu


def lire_gpu():
    """Mémoire et charge de la carte graphique de la tour (nvidia-smi par SSH, simple lecture).
    Renvoie {"libre_mo", "total_mo", "utilisation"} ou None si impossible à lire."""
    cible = tour._cible_ssh()
    if not cible:
        return None
    try:
        r = tour._ssh_brut(cible, "nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu "
                                  "--format=csv,noheader,nounits", timeout=20)
    except subprocess.TimeoutExpired:
        return None
    return gpu.analyser_nvidia_smi(r.stdout if r and r.returncode == 0 else "")
