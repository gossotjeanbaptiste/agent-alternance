import random
import sources


def ordre_pondere(c):
    """Ordre de passage des villes : tirage au hasard pondéré (une ville de poids 1 passe
    en général avant une ville de poids 0,2, mais l'ordre varie d'un jour à l'autre)."""
    poids = sources.poids_villes(c)
    return sorted(c["villes"], key=lambda v: random.random() ** (1 / max(poids[v["nom"]], 1e-6)), reverse=True)
