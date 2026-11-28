def nom_et_prenom(complet):
    """(nom, prénom) depuis « Prénom NOM » : les mots en majuscules forment le nom, sinon le dernier mot."""
    mots = str(complet or "").split()
    nom = [m for m in mots if m.isupper() and len(m) > 1]
    if not nom and mots:
        nom = mots[-1:]
    prenom = [m for m in mots if m not in nom]
    return " ".join(nom), " ".join(prenom)
