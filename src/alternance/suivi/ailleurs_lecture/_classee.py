from suivi import ailleurs_lecture


def _classee(m, entreprise, plateforme):
    """Réponse transmise par une plateforme, entreprise connue : le modèle dit seulement ce qu'elle annonce."""
    typ, resume = ailleurs_lecture.classement.classer_reponse(entreprise, m["sujet"], m["corps"])
    if resume.startswith("(classement impossible"):
        raise ailleurs_lecture.ModeleInjoignable(resume)
    return ailleurs_lecture.Lu(entreprise, typ, plateforme, resume=resume)
