import reponses as reponses_paquet


def en_liste(reponses):
    """[(titre, texte)] dans l'ordre du formulaire (pour l'affichage)."""
    return [(titre, reponses.get(cle, "")) for cle, titre, _ in reponses_paquet.QUESTIONS if reponses.get(cle)]
