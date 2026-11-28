import commun
import lettres


def _copies_en_memoire(changes, donnees):
    """Met à jour les copies en mémoire de l'interface (config de la routine, config de l'agent)."""
    if changes["alternance"]:
        commun.CFG.clear()
        commun.CFG.update(donnees["alternance"])
        lettres.CACHE["quand"] = 0
    if changes["agent"]:
        commun.agent.CONFIG.update(donnees["agent"])
