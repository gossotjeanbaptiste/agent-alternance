def _fiche_retenue(nom, item, naf, v):
    """Entreprise retenue (offre, ou candidature spontanée dans l'informatique), au format des autres sources."""
    wp = item.get("workplace") or {}
    offer = item.get("offer") or {}
    apply = item.get("apply") or {}
    loc = wp.get("location") or {}
    infos = [str(offer.get("description") or wp.get("description") or "")[:1200]]
    if naf:
        infos.append(f"Activité : {naf}")
    # (taille de l'entreprise volontairement absente : le modèle la recopiait dans les mails)
    if wp.get("website"):
        infos.append(f"Site : {wp['website']}")
    # Candidature possible sur le site de La Bonne Alternance (bouton « Postuler ») seulement
    # si elle a un destinataire pour l'entreprise (recipient_id) ; sinon la page n'est qu'une fiche.
    postulable = bool(apply.get("recipient_id")) or bool(offer and apply.get("url"))
    return {
        "entreprise": nom.title() if nom.isupper() else nom,
        "poste": offer.get("title") or "Candidature spontanée",
        "lieu": loc.get("address") or v["nom"], "contact": "", "email": "",
        "site": wp.get("website") or "", "telephone": apply.get("phone") or "",
        "siret": str(wp.get("siret") or ""),
        "lien": apply.get("url") or "", "lba_postulable": postulable, "activite": naf,
        "infos": " | ".join(i for i in infos if i),
        "source": f"La Bonne Alternance ({v['nom']})"}
