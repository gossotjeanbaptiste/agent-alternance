import importation_adresses


def _envoye(valeur):
    """Vrai si la case « envoyé » dit oui (« oui », « Oui ✅ », « x », « envoyé »…) ; vide, « non »… -> faux."""
    texte = importation_adresses.importation_suivi._norm_entete(valeur)
    return bool(texte) and texte.split()[0] in importation_adresses.OUI
