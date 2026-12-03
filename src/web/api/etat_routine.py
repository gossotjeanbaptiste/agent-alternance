from flask import jsonify
import routines
import api


@api.api.get("/routine")
def etat_routine():
    return jsonify({**routines.etat(), "file": routines.file_affichee()})
