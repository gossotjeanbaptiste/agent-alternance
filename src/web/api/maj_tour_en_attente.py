from flask import jsonify
import api


@api.api.get("/veille_tour/maj")
def maj_tour_en_attente():
    """Une mise à jour de Windows attend-elle un redémarrage sur la tour (lecture seule) ? Demandé par la page pendant
    que la question en quittant est affichée : l'avertissement s'y ajoute sans la retarder."""
    import veille_tour
    return jsonify(maj=veille_tour.mise_a_jour_en_attente())
