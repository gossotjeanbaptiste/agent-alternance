import agent
from agent import materiel


def carte_integree():
    """Nom de la carte graphique du processeur, ou "" s'il n'y en a pas."""
    return next((n for n in agent.cartes_graphiques() if materiel.est_integree(n)), "")
