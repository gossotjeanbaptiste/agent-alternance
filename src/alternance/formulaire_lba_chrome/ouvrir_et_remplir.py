import formulaire_lba_chrome


def ouvrir_et_remplir(lien, donnees, navigateur=None, site=False):
    """Ouvre la fiche dans le Chrome de LMAgent et remplit le formulaire (CV compris s'il est dans donnees["cv"]).
    navigateur : clé d'un autre navigateur bâti sur Chromium (Edge, Brave…) quand Chrome est absent.
    site : formulaire du site d'une entreprise (champs vides reconnus seulement). Renvoie (ok, message)."""
    import chrome
    if navigateur:
        from chrome import navigateurs
        onglet = chrome.ouvrir(lien, navigateurs.chemin(navigateur), f"navigateur_{navigateur}")
    else:
        onglet = chrome.ouvrir(lien)
    try:
        onglet.montrer()
        r = formulaire_lba_chrome._remplir(onglet, donnees, site)
        if site and not r.get("ok"):
            return False, ("Aucun champ reconnu sur cette page (formulaire ailleurs, ou dans un cadre d'un autre site) : "
                           "la page est ouverte dans Chrome, remplis-la à la main.")
        if not r.get("ok"):
            return False, formulaire_lba_chrome.RAISONS.get(r.get("raison"), "Remplissage impossible : remplis le formulaire à la main.")
        faits = r.get("faits") or []
        message = f"Formulaire prérempli dans {navigateurs.nom(navigateur) if navigateur else 'Chrome'} ({len(faits)} champs)"
        message += (f", CV joint ({donnees['cv']['nom']})" if "cv" in faits else
                    " ; aucun CV (PDF ou Word de moins de 3 Mo) : joins-le à la main")
        envoi = "coche ce qu'il faut et envoie toi-même" if site else "clique « J'envoie ma candidature spontanée »"
        return True, message + f". Relis puis {envoi}, et enfin « ✅ Envoyée » ici."
    finally:
        onglet.fermer()
