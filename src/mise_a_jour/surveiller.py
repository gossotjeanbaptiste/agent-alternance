import os
import mise_a_jour


def surveiller(routine_en_cours, journal=print, fermer=lambda: os._exit(0)):
    """Vérifie toutes les INTERVALLE_H heures (fil en arrière-plan) ; installe si aucune routine ne tourne,
    puis ferme LMAgent avec fermer() (l'installeur le relance)."""
    import threading
    import time

    def boucle():
        while True:
            time.sleep(mise_a_jour.INTERVALLE_H * 3600)
            auto, _ = mise_a_jour.reglages()
            if auto and mise_a_jour.emplacements.INSTALLEE and not routine_en_cours():
                lancee, _ = mise_a_jour.verifier(journal=journal)
                if lancee:
                    fermer()
    threading.Thread(target=boucle, daemon=True).start()
