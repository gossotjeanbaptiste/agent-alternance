import lba_recherche


def trouver(entreprise, siret, adresse):
    """(fiche, raison) : fiche = {"lien", "activite"} si l'entreprise est sur La Bonne Alternance avec un formulaire,
    sinon None et la raison, à montrer à l'utilisateur."""
    c = lba_recherche.CFG["la_bonne_alternance"]
    if not c.get("jeton_api"):
        return None, "pas de jeton API La Bonne Alternance (Paramètres)"
    if not adresse:
        return None, "adresse de l'entreprise inconnue"
    item = None
    try:
        point = lba_recherche.coordonnees(adresse)
        if not point:
            return None, f"adresse introuvable ({adresse})"
        # d'abord parmi les recruteurs de tes métiers (codes ROME), puis parmi tous
        for romes in (c.get("codes_rome") or [], []):
            item = next((i for i in lba_recherche._recruteurs(*point, romes) if lba_recherche._meme_entreprise(i, entreprise, siret)), None)
            if item:
                break
    except Exception as e:
        return None, f"La Bonne Alternance ne répond pas ({e})"
    if not item:
        return None, "introuvable sur La Bonne Alternance"
    apply = item.get("apply") or {}
    if not apply.get("recipient_id") or not apply.get("url"):
        return None, "sur La Bonne Alternance, mais sans formulaire de candidature"
    naf = (((item.get("workplace") or {}).get("domain") or {}).get("naf") or {}).get("label") or ""
    return {"lien": apply["url"], "activite": naf}, ""
