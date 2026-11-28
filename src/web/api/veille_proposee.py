from flask import jsonify
import api


@api.api.get("/veille_tour")
def veille_proposee():
    """Le bouton ⏻ doit-il demander « Mettre aussi la tour en veille ? » (réglage coché et tour utilisée) ?"""
    import veille_tour
    return jsonify(proposer=veille_tour.active())
