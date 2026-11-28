import tour
from tour import alimentation


def redemarrer(delai=60, log=alimentation._print):
    return tour._ssh_action(f"shutdown /r /t {delai} /c 'Redémarrage demandé à distance (lm_agent)'",
                            f"Redémarrage de la tour dans {delai} s (annulable : python src\\tour annuler)", log)
