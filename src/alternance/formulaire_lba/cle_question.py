import formulaire_lba


def cle_question(intitule):
    """Clé de la réponse LMAgent qui correspond à une question du site (None si aucune)."""
    t = str(intitule or "").lower()
    return next((cle for cle, mots in formulaire_lba.MOTS_QUESTIONS.items() if any(m in t for m in mots)), None)
