import mise_a_jour


def au_demarrage(journal=print):
    """Appelé avant d'ouvrir l'interface : renvoie True si LMAgent doit se fermer pour s'installer."""
    auto, _ = mise_a_jour.reglages()
    if not (mise_a_jour.emplacements.INSTALLEE and auto):
        return False
    lancee, message = mise_a_jour.verifier(journal=journal)
    journal(message)
    return lancee
