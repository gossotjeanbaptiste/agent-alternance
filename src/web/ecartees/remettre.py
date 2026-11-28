import refus


def remettre(identifiant):
    """Remet une entreprise abandonnée dans la liste à examiner."""
    return refus.decider(identifiant, "")
