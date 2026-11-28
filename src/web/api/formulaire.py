from flask import jsonify
from flask import request
import api


@api.api.post("/formulaire")
def formulaire():
    """« Ouvrir le formulaire prérempli » : formulaire La Bonne Alternance rempli dans Chrome (jamais envoyé) ;
    Chrome absent : renvoie les navigateurs installés, la page redemande avec celui choisi."""
    import formulaire_web
    d = request.get_json(force=True, silent=True) or {}
    try:
        ligne = int(d.get("ligne"))
    except (TypeError, ValueError):
        return jsonify(ok=False, message="Ligne invalide."), 400
    from chrome import navigateurs
    navigateur = str(d.get("navigateur") or "") or None   # choisi dans la page quand Chrome est absent
    if navigateur and navigateur != navigateurs.DEFAUT and navigateur not in navigateurs.NAVIGATEURS:
        return jsonify(ok=False, message="Navigateur inconnu."), 400
    ok, message, extra = formulaire_web.ouvrir_formulaire(ligne, str(d.get("entreprise") or ""), request.host,
                                                          navigateur)
    if extra.get("navigateurs"):                            # Chrome absent : la page demande lequel
        return jsonify(ok=False, message=message, **extra)
    return jsonify(ok=ok, message=message, **extra), (200 if ok else 400)
