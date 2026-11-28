from flask import jsonify
import api


@api.api.get("/mise_a_jour/etat")
def etat_mise_a_jour():
    """Y a-t-il une nouvelle version ? (bandeau des pages, Paramètres) : résultat de la dernière vérification faite
    en arrière-plan (mise_a_jour.annoncer), sans attendre le réseau."""
    import emplacements
    import mise_a_jour
    return jsonify(**mise_a_jour.DISPONIBLE, actuelle=mise_a_jour.__version__, installee=emplacements.INSTALLEE)
