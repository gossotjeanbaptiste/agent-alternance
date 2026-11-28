import agent
from agent import npu_installation


def installer(log=None):
    """Installe ce qui manque. Renvoie True si tout est prêt."""
    log = log or agent.say
    try:
        if not npu_installation.exe().exists():
            npu_installation.installer_ovms(log)
        if not (npu_installation.dossier_modele() / "graph.pbtxt").exists():
            npu_installation.installer_modele(log)
        log("   ✅ OpenVINO et le modèle NPU installés")
        return True
    except Exception as e:
        log(f"   ⚠️ Installation pour le NPU impossible : {e}")
        return False
