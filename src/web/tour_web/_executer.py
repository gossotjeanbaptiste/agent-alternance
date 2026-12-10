from datetime import datetime
import tour_web


def _executer(nom):
    def log(m):
        tour_web.ETAT["messages"].append(f"[{datetime.now():%H:%M:%S}] {m.strip()}")
    tour_web.ETAT["messages"] = []
    try:
        if nom == "reveiller":
            tour_web.tour.reveiller(log=log)
        elif nom == "serveur":
            tour_web.tour.demarrer_serveur(log=log)
        elif nom == "veille":
            tour_web.tour.veille(log=log)
        elif nom == "eteindre":
            tour_web._eteindre(log)
        elif nom == "annuler_arret" and tour_web.tour.annuler(log=log):
            tour_web.ETAT["arret"] = None
        elif nom == "fermer_lmstudio":
            tour_web.tour.LMSTUDIO_OUVERT_PAR_SCRIPT = True
            tour_web.tour.fermer_lmstudio_si_ouvert(log=log)
        log("Terminé.")
    except Exception as e:
        log(f"Erreur : {e}")
    finally:
        tour_web.ETAT["action"] = None
