import candidatures


def _statut(o, objet, corps, notes):
    """Statut selon le canal (mail, formulaire La Bonne Alternance, formulaire du site, adresse à trouver) ; objet
    et corps adaptés à une candidature par formulaire. Renvoie (statut, objet, corps) ; o et notes complétés."""
    lba = bool(o.get("lba_postulable"))  # formulaire « Postuler » disponible sur La Bonne Alternance
    if o.get("email"):
        statut = "Brouillon"
    elif lba:
        # pas d'adresse, mais candidature spontanée possible via le formulaire La Bonne Alternance :
        # le brouillon sert de lettre à copier-coller dans ce formulaire
        statut = candidatures.LBA
        objet = f"[À postuler sur La Bonne Alternance] {objet}"
        corps = f"Lien pour postuler : {o['lien']}\n\n{corps}"
    elif o.get("formulaire"):
        # pas d'adresse, mais un formulaire de contact sur le site de l'entreprise
        statut = candidatures.FORMULAIRE
        if o.get("lien"):
            quoi = "Fiche La Bonne Alternance (pas de bouton Postuler)" if "labonnealternance" in o["lien"] else "Offre"
            notes.append(f"{quoi} : {o['lien']}")
        o["lien"] = o["formulaire"]
        objet = f"[À postuler via le formulaire du site] {objet}"
        corps = f"Lien pour postuler : {o['lien']}\n\n{corps}"
    else:
        statut = "Brouillon (adresse à trouver)"
    return statut, objet, corps
