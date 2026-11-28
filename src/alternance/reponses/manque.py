import reponses as reponses_paquet


def manque(statut, lien, lettre_connue, deja):
    """[« la lettre », « les réponses »] : ce qu'il reste à écrire pour une candidature par formulaire
    (bouton « Écrire ce qui manque » et routine « Réponses La Bonne Alternance »)."""
    a_faire = [] if lettre_connue else ["la lettre"]
    if reponses_paquet.questions_attendues(statut) and not reponses_paquet.a_des_reponses(deja.get(lien)):
        a_faire.append("les réponses")
    return a_faire
