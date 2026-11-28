def _donnees(lien):
    """(données du formulaire, CV choisi, remarque sur le CV)."""
    import formulaire_lba
    import lettres
    import reponses
    try:
        les_lettres, sig = lettres.lettres_et_signature()
    except Exception:
        les_lettres, sig = {}, ""
    lettre = les_lettres.get(lien) or ""
    if lettre and sig:
        lettre = f"{lettre}\n\n{sig}"
    donnees = formulaire_lba.champs(lettre, reponses.lire().get(lien) or {})
    cv, remarque = formulaire_lba.cv_du_formulaire()
    donnees["cv"] = formulaire_lba.cv_pour_le_navigateur(cv)
    return donnees, remarque
