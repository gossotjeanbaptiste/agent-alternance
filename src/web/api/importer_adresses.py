from flask import jsonify
from flask import request
import routines
import api


@api.api.post("/a_trouver/importer")
def importer_adresses():
    """« 📥 Importer les adresses trouvées » (page À postuler) : fichier rendu par l'IA (CSV de l'export avec la
    colonne email remplie, tableau Markdown, Excel…) ; adresses notées sur les candidatures « adresse à trouver »,
    puis leurs brouillons réadressés dans la messagerie."""
    import importation_adresses
    import importation_suivi
    f = request.files.get("fichier")
    if f is None or not f.filename:
        return jsonify(ok=False, message="Choisis le fichier des adresses trouvées."), 400
    if routines.en_cours():
        return jsonify(ok=False, message="Une routine est en cours : attends qu'elle se termine pour importer."), 409
    donnees = f.read(importation_suivi.TAILLE_MAX + 1)
    if len(donnees) > importation_suivi.TAILLE_MAX:
        return jsonify(ok=False, message="Fichier trop gros (20 Mo maximum)."), 400
    ok, message = importation_adresses.importer(f.filename, donnees)
    if ok:   # brouillons adressés à « (adresse à trouver) » : réadressés tout de suite (sinon par la routine Relances)
        import lettres
        message += lettres.readresser_brouillons()
    return jsonify(ok=ok, message=message), (200 if ok else 400)
