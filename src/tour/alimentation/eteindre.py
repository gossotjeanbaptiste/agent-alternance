import tour
from tour import alimentation


def eteindre(delai=60, log=alimentation._print):
    return tour._ssh_action(f"shutdown /s /t {delai} /c 'Arrêt demandé à distance (lm_agent)'",
                            f"Arrêt de la tour dans {delai} s (annulable : python src\\tour annuler)", log)
