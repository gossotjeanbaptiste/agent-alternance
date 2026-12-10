import time
import tour_web


def _eteindre(log):
    """Bouton « ⏻ Éteindre la tour » : mêmes protections qu'en quittant (routine en cours, carte graphique occupée),
    LM Studio fermé sur la tour d'abord, puis arrêt dans DELAI_ARRET s (annulable depuis la page)."""
    import routines
    import veille_tour
    t = tour_web.tour
    if routines.en_cours():
        log("⏻ Tour laissée allumée : une routine tourne et s'en sert.")
        return False
    if t.gpu_occupe(log=log):
        log("⏻ Tour laissée allumée : sa carte graphique est occupée (quelqu'un s'en sert).")
        return False
    veille_tour._fermer_lmstudio(t, log)
    if not t.eteindre(delai=tour_web.DELAI_ARRET, log=log):
        return False
    tour_web.ETAT["arret"] = time.time() + tour_web.DELAI_ARRET
    return True
