import re


def cle_fiche(url):
    """Identifiant d'une fiche La Bonne Alternance : (« recruteurs_lba », SIRET) pour …/emploi/recruteurs_lba/<SIRET>/<nom>,
    ou (type, identifiant) d'une offre ; None si l'adresse n'est pas une fiche."""
    m = re.search(r"labonnealternance\.apprentissage\.beta\.gouv\.fr/emploi/([\w-]+)/([\w-]+)", str(url or ""))
    return (m.group(1), m.group(2)) if m else None
