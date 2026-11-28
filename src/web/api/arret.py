from flask import jsonify
import api


@api.api.get("/arret")
def arret():
    """Journal de la fermeture en cours (LM Studio fermé sur la tour, mise en veille), affiché par la page."""
    import veille_tour
    return jsonify(lignes=veille_tour.ARRET["lignes"], fini=veille_tour.ARRET["fini"])
