def _ouvrir_dans(navigateur, lien, donnees, port, extension, site=False):
    """Navigateur choisi (Chrome absent) : l'extension LMAgent qui y est installée, la page seule (lettre copiée),
    ou le navigateur piloté comme Chrome. Renvoie (ok, message, extra)."""
    from chrome import navigateurs
    extra = {}
    if extension and navigateurs.chromium(navigateur):
        import extension_lba        # extension LMAgent installée dans ce navigateur (Opera GX, Edge…)
        extension_lba.ouvrir_dans_chrome(lien, extension_lba.deposer(donnees), port, navigateur)
        extra["lettre"] = donnees["applicant_message"]
        return True, (f"Fiche ouverte dans {navigateurs.nom(navigateur)} : l'extension LMAgent remplit le "
                      "formulaire (rien ne se remplit ? installe-la dans ce navigateur, voir l'aide en haut "
                      "de la page" + ("; la lettre est aussi copiée" if extra["lettre"] else "")
                      + "). Relis puis envoie toi-même, et enfin « ✅ Envoyée » ici"), extra
    if not navigateurs.chromium(navigateur):
        navigateurs.ouvrir_page(navigateur, lien)
        extra["lettre"] = donnees["applicant_message"]
        return True, (f"Page ouverte dans {navigateurs.nom(navigateur)} : le préremplissage ne marche "
                      "qu'avec Chrome, Edge, Brave, Vivaldi, Opera ou Opera GX. Remplis le formulaire à la main"
                      + (" (lettre copiée : Ctrl+V)" if extra["lettre"] else "")
                      + ", envoie-le toi-même, puis « ✅ Envoyée » ici"), extra
    import formulaire_lba_chrome
    ok, message = formulaire_lba_chrome.ouvrir_et_remplir(lien, donnees, navigateur, site=site)
    return ok, message, extra
