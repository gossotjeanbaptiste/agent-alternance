import auth


def _verifier_nouveau(ident, mdp, confirmation):
    if not ident or len(ident) > 60:
        return "Identifiant vide ou trop long."
    if len(mdp) < auth.LONGUEUR_MIN:
        return f"Mot de passe trop court : au moins {auth.LONGUEUR_MIN} caractères."
    if mdp != confirmation:
        return "Les deux mots de passe ne sont pas identiques."
    return None
