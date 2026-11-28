import tour
from tour import alimentation


def annuler(log=alimentation._print):
    return tour._ssh_action("shutdown /a", "Arrêt / redémarrage annulé", log)
