from flask import jsonify
import api


@api.api.get("/veille_tour")
def veille_proposee():
    """Le bouton ⏻ doit-il demander « La tour est allumée : que faire ? » (réglage coché, tour utilisée et allumée :
    ~1,4 s au plus) ? Textes d'aide de la question donnés avec."""
    import veille_tour
    return jsonify(proposer=veille_tour.a_proposer(), aide=veille_tour.AIDE_EXTINCTION, maj=veille_tour.MAJ_EN_ATTENTE)
