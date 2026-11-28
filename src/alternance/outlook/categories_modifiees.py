import re


def categories_modifiees(actuelles, nom, ajouter, sep=";"):
    """Catégories d'un mail après ajout / retrait de nom, ou None si rien ne change."""
    liste = [c.strip() for c in re.split(r"[,;]", actuelles or "") if c.strip()]
    if (nom in liste) == ajouter:
        return None
    liste = liste + [nom] if ajouter else [c for c in liste if c != nom]
    return f"{sep} ".join(liste)
