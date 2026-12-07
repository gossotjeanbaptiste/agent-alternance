import extension_lba


def donnees_site(url, origine):
    """Clic sur l'icône de l'extension LMAgent sur le site d'une entreprise : identité, CV et, si une seule candidature
    « formulaire du site » a sa lettre enregistrée pour ce site (même nom de domaine, sans « www. »), cette lettre
    signée. Seulement pour l'extension LMAgent (origine vérifiée), sinon None. Ni messagerie ni modèle."""
    import chemins  # noqa: F401
    from urllib.parse import urlsplit
    import formulaire_lba
    import postuler
    import reponses
    hote = lambda u: (urlsplit(str(u or "")).hostname or "").removeprefix("www.")  # noqa: E731
    if origine != extension_lba.ORIGINE or not hote(url) or "labonnealternance" in hote(url):
        return None
    toutes = reponses.lire()
    lettres = {str(v.get("lettre") or "").strip() for k, v in toutes.items() if hote(k) == hote(url)} - {""}
    lettre = lettres.pop() if len(lettres) == 1 else ""   # deux candidatures sur le même site : on ne choisit pas
    sig = postuler.signature() if lettre else ""
    donnees = formulaire_lba.champs(f"{lettre}\n\n{sig}" if sig else lettre, {})
    cv, _ = formulaire_lba.cv_du_formulaire()
    donnees["cv"] = formulaire_lba.cv_pour_le_navigateur(cv)
    donnees["connue"] = bool(lettre)
    return donnees
