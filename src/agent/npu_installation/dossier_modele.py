from agent import npu_installation


def dossier_modele():
    return npu_installation.dossier() / "modeles" / npu_installation.modele()
