from flask import redirect
from flask import render_template
from flask import request
import pages


@pages.pages.route("/connexion")
def connexion():
    """Création du compte au premier lancement, sinon connexion."""
    import auth
    import securite
    suite = securite.suite_sure(request.args.get("suite"))
    if securite.connecte():
        return redirect(suite)
    return render_template("connexion.html", creation=not auth.compte_existe(), identifiant=auth.identifiant(),
                           longueur_min=auth.LONGUEUR_MIN, suite=suite)
