from flask import render_template
import pages


@pages.pages.route("/parametres")
def page_parametres():
    import parametres
    import reglages_web
    signature, debut = parametres.lire()
    ajouter, fichier = parametres.ajouter_signature()
    return render_template("parametres.html", page="parametres", champs=parametres.CHAMPS,
                           signature=signature, debut=debut, ajouter=ajouter, fichier=fichier,
                           interdits=parametres.lire_interdits(), profil=parametres.lire_profil(),
                           version=__import__("version").__version__, installee=__import__("emplacements").INSTALLEE,
                           categories=__import__("categories_reglages").categories(reglages_web.sections()))
