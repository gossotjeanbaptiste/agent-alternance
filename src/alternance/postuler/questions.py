import reponses


def questions(s, row):
    """Vrai si le formulaire de cette ligne pose les trois questions (offre La Bonne Alternance, pas spontanée)."""
    return reponses.questions_attendues(s.get(row, "Statut"), s.get(row, "Poste"))
