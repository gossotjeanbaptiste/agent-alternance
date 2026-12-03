def libelle(nom, essai=False, fois=1, depuis=None):
    """Nom d'une routine tel qu'il est noté (journal, avancement, file d'attente) : « relances ×3, mails depuis le 01/12 (essai) »."""
    texte = nom + (f" ×{fois}" if fois > 1 else "") + (f", mails depuis le {depuis:%d/%m}" if depuis else "")
    return texte + (" (essai)" if essai else "")
