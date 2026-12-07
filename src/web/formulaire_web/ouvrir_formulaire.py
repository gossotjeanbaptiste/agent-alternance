import commun
import reglages
import formulaire_web


def ouvrir_formulaire(n_ligne, entreprise, hote="127.0.0.1:8765", navigateur=None):
    """Ouvre et remplit le formulaire de la ligne n_ligne. N'envoie jamais rien.
    Renvoie (ok, message, extra) ; extra : {"navigateurs": [...]} quand Chrome est absent et qu'aucun navigateur
    n'est choisi (la page demande lequel), {"lettre": ...} quand le navigateur choisi ne peut pas être prérempli."""
    import chrome
    from chrome import navigateurs
    lien, site, erreur = formulaire_web._lien_formulaire(formulaire_web.Suivi(commun.chemin_tableau()), n_ligne, entreprise)
    if erreur:
        return False, erreur, {}
    if not navigateur and not chrome.trouver_chrome():
        return False, "Google Chrome introuvable sur ce PC : choisis un autre navigateur.", \
            {"navigateurs": navigateurs.installes()}
    navigateur = navigateurs.reel(navigateur) if navigateur else None   # « par défaut » : Opera GX, Edge…
    donnees, remarque = formulaire_web._donnees(lien)
    port = int(hote.rsplit(":", 1)[1]) if ":" in hote else 80
    extension = not site and reglages.valeur("la_bonne_alternance.ouverture") == formulaire_web.EXTENSION
    try:
        if navigateur:
            ok, message, extra = formulaire_web._ouvrir_dans(navigateur, lien, donnees, port, extension, site)
        else:
            (ok, message), extra = formulaire_web._ouvrir_dans_chrome(lien, donnees, port, extension, site), {}
    except Exception as e:      # navigateur fermé en cours de route…
        return False, f"Formulaire non prérempli : {e}", {}
    return ok, formulaire_web._completer_message(ok, message, donnees, remarque, site), extra
