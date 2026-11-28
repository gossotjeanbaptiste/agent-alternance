import agent
from agent import moteur


def _famille_voulue(famille):
    """Famille de moteurs à utiliser : celle demandée, sinon d'après la carte graphique de ce PC. Le réglage « gpu »
    (autre que auto) impose la famille des cartes graphiques ; le processeur reste le processeur."""
    voulu = agent.CONFIG.get("gpu", "auto")
    if famille is None:
        gpu = agent.type_gpu() if voulu == "auto" else voulu
        return moteur.FAMILLES.get(gpu, "cpu")
    if famille != "cpu" and voulu not in ("auto", "cpu"):
        return moteur.FAMILLES.get(voulu, famille)
    return famille
