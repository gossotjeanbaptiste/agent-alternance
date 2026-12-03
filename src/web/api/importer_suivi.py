from flask import jsonify
from flask import request
import routines
import api


@api.api.post("/suivi/importer")
def importer_suivi():
    """« Importer un tableau de suivi » (page Suivi, assistant) : fichier de n'importe quel format courant."""
    import importation_suivi
    f = request.files.get("fichier")
    if f is None or not f.filename:
        return jsonify(ok=False, message="Choisis le fichier de ton tableau de suivi."), 400
    if routines.en_cours():
        return jsonify(ok=False, message="Une routine est en cours : attends qu'elle se termine pour importer."), 409
    donnees = f.read(importation_suivi.TAILLE_MAX + 1)
    if len(donnees) > importation_suivi.TAILLE_MAX:
        return jsonify(ok=False, message="Fichier trop gros (20 Mo maximum)."), 400
    import importation_adresses
    if importation_adresses.est_fichier_adresses(f.filename, donnees):   # retour de « Exporter pour une IA »
        ok, message = importation_adresses.importer(f.filename, donnees)
        if ok:
            import lettres
            message += lettres.readresser_brouillons()
        return jsonify(ok=ok, message="Fichier des adresses trouvées reconnu (retour de « Exporter pour une IA ») : "
                                      "adresses notées sur les candidatures sans adresse. " + message), (200 if ok else 400)
    ok, message = importation_suivi.importer(f.filename, donnees)
    return jsonify(ok=ok, message=message), (200 if ok else 400)
