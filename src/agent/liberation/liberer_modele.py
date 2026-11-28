import agent
import subprocess
from agent import liberation


def liberer_modele():
    """Décharge le modèle s'il a été chargé par le script (appelé automatiquement à la fin).
    Dans une boucle de passages, seul le dernier passage referme (voir src/boucle/)."""
    liberation._reprendre_boucle()
    if liberation._garder_pour_le_passage_suivant():
        return
    while agent.A_DECHARGER:
        m = agent.A_DECHARGER.pop()
        try:
            agent._lms("unload", m, timeout=120)
            agent.log("🧹 Modèle déchargé (mémoire de la carte graphique libérée)")
            print("🧹 Modèle déchargé")
        except Exception as e:
            agent.log(f"⚠️ Déchargement impossible : {e}")
    try:
        agent.npu.arreter()                  # OpenVINO (NPU), s'il a été lancé par le script
    except Exception as e:
        agent.log(f"⚠️ Arrêt d'OpenVINO impossible : {e}")
    if agent.LMSTUDIO_OUVERT_PAR_SCRIPT:
        agent.LMSTUDIO_OUVERT_PAR_SCRIPT = False
        agent._lms("server", "stop", timeout=60)
        subprocess.run(["taskkill", "/IM", "Bionic.exe", "/F"], capture_output=True)
        agent.log("🧹 LM Studio fermé (il avait été ouvert par le script)")
        print("🧹 LM Studio fermé")
