import agent
from agent import npu


def demarrer():
    """URL du serveur NPU prêt, ou None (on passe au suivant). Installe OpenVINO la première fois si permis."""
    inst = agent.npu_installation
    if npu.pret():
        return npu.url()
    if not inst.installe():
        if not agent.CONFIG.get("npu_installation_auto", True):
            agent.say("   NPU présent mais OpenVINO pas installé (réglage « npu_installation_auto » coupé) : on passe au suivant")
            return None
        agent.say("   Première utilisation du NPU : installation d'OpenVINO et du modèle (une seule fois)")
        if not inst.installer(agent.say):
            return None
    agent.say(f"   Démarrage d'OpenVINO sur le NPU ({inst.modele()})...")
    journal = open(agent.LOGS / "ovms.log", "a", encoding="utf-8")
    proc = npu.subprocess.Popen([str(inst.exe()), "--rest_port", str(npu.PORT), "--rest_bind_address", "127.0.0.1",
                                 "--model_path", str(inst.dossier_modele()), "--model_name", npu.NOM],
                                stdout=journal, stderr=npu.subprocess.STDOUT, stdin=npu.subprocess.DEVNULL,
                                creationflags=getattr(npu.subprocess, "CREATE_NO_WINDOW", 0))
    npu._fichier_pid().write_text(str(proc.pid), encoding="ascii")
    return npu._attendre_pret(proc)
