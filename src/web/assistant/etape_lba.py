import assistant


def etape_lba(d):
    noms = [n.strip() for n in str(d.get("villes") or "").splitlines() if n.strip()]
    if not noms:
        return False, "Indique au moins une ville (une par ligne), la première sert de référence."
    connues = assistant._villes_connues()
    villes, inconnues = [], []
    try:
        for n in noms:
            v = assistant._ville_saisie(n) or connues.get(assistant._cle(n)) or assistant.coordonnees(n)
            (villes.append(v) if v else inconnues.append(n))
    except Exception as e:
        return False, f"Recherche des villes impossible ({e}) : vérifie ta connexion Internet."
    if inconnues:
        return False, ("Villes introuvables : " + ", ".join(inconnues)
                       + ". Corrige le nom, ou indique la position à la main : « Nom ; latitude ; longitude ».")
    try:
        rayon = int(d.get("rayon") or 25)
    except ValueError:
        return False, "Rayon : nombre de kilomètres attendu."
    modifs = {"la_bonne_alternance.villes": villes, "la_bonne_alternance.centre": villes[0],
              "la_bonne_alternance.villes_prioritaires": [villes[0]["nom"]], "la_bonne_alternance.rayon_km": rayon}
    jeton = str(d.get("jeton") or "").strip()
    if jeton:
        modifs["la_bonne_alternance.jeton_api"] = jeton
    assistant._ecrire_alternance(modifs)
    return True, f"{len(villes)} ville(s) enregistrée(s)."
