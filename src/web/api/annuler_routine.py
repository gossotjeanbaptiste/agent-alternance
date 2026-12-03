from flask import jsonify
import routines
import api


@api.api.post("/annuler_routine")
def annuler_routine():
    """Bouton « Annuler » de la page Routines : la file d'attente est vidée aussi (sinon la suivante démarrerait
    aussitôt, pendant le déchargement du modèle de celle qu'on arrête)."""
    ok, message = routines.annuler()
    if ok and (n := routines.retirer_de_la_file()):
        message += f" {n} routine(s) en attente retirée(s) de la file."
    return jsonify(ok=ok, message=message), (200 if ok else 409)
