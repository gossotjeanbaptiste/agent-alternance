def _completer_message(ok, message, donnees, remarque, site=False):
    """Message final : ce qui manque encore (lettre, réponses) et la remarque sur les données, s'il y en a."""
    manque = [quoi for quoi, present in (("la lettre", donnees["applicant_message"]),
                                         ("les réponses", donnees["reponses"] or site)) if not present]
    if ok and manque:
        message += f" (pas encore de {' ni de '.join(manque)} : « ✍️ Écrire ce qui manque » d'abord, puis rouvre)"
    if remarque:
        message += f" (Attention : {remarque}.)"
    return message
