from flask import jsonify
import rapport
from rapport import api


@api.api_rapport.get("/etat")
def etat():
    return jsonify(rapport.ia.ETAT)
