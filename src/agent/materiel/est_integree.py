from agent import materiel


def est_integree(nom):
    """Vrai pour la carte graphique d'un processeur Intel ou AMD (pas les écrans virtuels, Microsoft Basic…)."""
    return bool(materiel.INTEGREE.search(nom)) and not materiel.est_dediee(nom)
