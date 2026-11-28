from flask import jsonify
import icone_tache
import routines
import api


@api.api.post("/mise_a_jour")
def mise_a_jour_maintenant():
    """Vérifie tout de suite ; si une version plus récente s'installe, l'interface se ferme puis redémarre."""
    import emplacements
    import mise_a_jour
    if not emplacements.INSTALLEE and routines.en_cours():     # git pull sous une routine en cours : non
        return jsonify(ok=False, message="Une routine est en cours : attends qu'elle se termine pour mettre à jour.")
    lancee, message = mise_a_jour.verifier()
    if lancee:
        api.threading.Timer(1.0, icone_tache.quitter).start()
    return jsonify(ok=True, message=message, redemarrage=lancee)
