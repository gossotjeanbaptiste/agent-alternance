from flask import jsonify
from flask import request
import icone_tache
import routines
import api


@api.api.post("/quitter")
def quitter():
    """Arrête l'interface (le serveur web). Une routine lancée continue jusqu'au bout."""
    continue_routine = routines.en_cours()
    import veille_tour
    veille_tour.ARRET.update(lignes=[], fini=False)      # nouveau journal de fermeture, lu par la page
    # laisse le temps d'envoyer la réponse ; la tour n'est mise en veille ou éteinte que si l'utilisateur l'a choisi
    choix = (request.get_json(silent=True, force=True) or {}).get("choix")
    choix = choix if choix in veille_tour.CHOIX else ""
    api.threading.Timer(0.5, icone_tache.quitter, kwargs={"par_l_utilisateur": True, "choix": choix}).start()
    return jsonify(ok=True, routine=continue_routine)
