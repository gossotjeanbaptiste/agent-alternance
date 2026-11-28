import agent
from agent import materiel


def carte_dediee():
    """Nom de la carte graphique dédiée de ce PC, ou "" s'il n'y en a pas."""
    return next((n for n in agent.cartes_graphiques() if materiel.est_dediee(n)), "")
