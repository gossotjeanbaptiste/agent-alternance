import agent


def _fichier_pid():
    return agent.npu_installation.dossier() / "ovms.pid"
