def questions_attendues(statut, poste=None):
    """Vrai si le formulaire pose les trois questions : toute candidature par le formulaire La Bonne Alternance,
    offre ou candidature spontanée (le site les demande dans les deux cas). Formulaire du site : la lettre seule."""
    from tableau import LBA
    return statut == LBA
