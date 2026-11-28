from agent import npu_installation


def installe():
    """OVMS et le modèle sont-ils là (graphe compris) ?"""
    return npu_installation.exe().exists() and (npu_installation.dossier_modele() / "graph.pbtxt").exists()
