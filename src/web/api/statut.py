from datetime import date
from flask import jsonify
from flask import request
import lettres
import suivi_donnees
import api


@api.api.post("/statut")
def statut():
    d = request.get_json(force=True)
    if d.get("statut") not in api.STATUTS:
        return jsonify(ok=False, message="Statut inconnu."), 400
    champs = {"Statut": d["statut"]}
    email = str(d.get("email") or "").strip()
    if email:   # candidature « adresse à trouver » envoyée : adresse(s) notée(s) pour le suivi des réponses et la relance
        from mails import verifier_adresses
        email, invalides = verifier_adresses(email)
        if invalides:
            return jsonify(ok=False, message=f"Adresse mail invalide : {', '.join(invalides)}"), 400
        champs["Email"] = email
    if d["statut"].startswith("Candidaté") and d.get("postule"):
        champs.update({"Date envoi": date.today(), "Dernière action": date.today()})
        if d["statut"] == "Candidaté (mail)":  # candidature par mail marquée envoyée : relance prévue comme pour un envoi détecté
            from jours import date_relance
            champs["Relance prévue"] = date_relance(date.today())
    ok, message = suivi_donnees.modifier(int(d["ligne"]), d["entreprise"], champs)
    if ok and d["statut"] == "Abandonné" and d.get("brouillon_a"):
        message += " " + lettres.supprimer_brouillons(d["brouillon_a"])
    return jsonify(ok=ok, message=message)
