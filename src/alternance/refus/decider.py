import refus


def decider(identifiant, decision):
    """Note la décision (« Abandonnée », « Candidature demandée le … » ou "" pour remettre). Renvoie (ok, message)."""
    tout = refus.lire()
    if identifiant not in tout:
        return False, "Entreprise introuvable dans la liste (elle a changé) : recharge la page."
    tout[identifiant]["Décision"] = decision
    try:
        refus.ecrire(tout)
    except PermissionError:
        return False, f"{refus.FICHIER.name} est ouvert dans Excel : ferme-le puis réessaie."
    return True, "Enregistré."
