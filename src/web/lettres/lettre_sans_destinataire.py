def lettre_sans_destinataire(entreprise, brouillons):
    """Lettre du brouillon sans adresse qui parle de cette entreprise (nom dans l'objet ou le texte), ou None."""
    from tableau import norm
    nom = norm(entreprise)
    if len(nom) < 3:
        return None
    for objet, texte in brouillons:
        if nom in norm(objet) or nom in norm(texte):
            return texte
    return None
