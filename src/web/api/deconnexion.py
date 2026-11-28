from flask import jsonify
from flask import session
import api


@api.api.post("/deconnexion")
def deconnexion():
    session.clear()
    return jsonify(ok=True, message="Déconnecté.")
