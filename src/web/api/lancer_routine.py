from datetime import date
from flask import abort
from flask import jsonify
from flask import request
import routines
import api


@api.api.post("/routine/<nom>")
def lancer_routine(nom):
    if nom not in routines.SCRIPTS:
        abort(404)
    donnees = request.get_json(silent=True, force=True) or {}
    try:
        fois = int(donnees.get("fois") or 1)
    except (TypeError, ValueError):
        fois = 1
    try:   # mails envoyés et reçus lus à partir de ce jour (vide : fenêtre habituelle)
        depuis = date.fromisoformat(donnees["depuis"]) if donnees.get("depuis") else None
    except (TypeError, ValueError):
        return jsonify(ok=False, message="Date « depuis » invalide."), 400
    if routines.en_cours() or routines.FILE:   # une routine tourne (ou d'autres attendent) : elle attend son tour
        position = routines.mettre_en_file(nom, bool(donnees.get("essai")), fois, depuis)
        if not position:
            return jsonify(ok=False, message="File d'attente pleine : retire une routine en attente."), 409
        return jsonify(ok=True, attente=position, message=f"« {routines.NOMS.get(nom, nom)} » démarrera après la routine "
                       f"en cours (n° {position} dans la file d'attente).")
    routines.lancer(nom, bool(donnees.get("essai")), fois, depuis)
    return jsonify(ok=True)
