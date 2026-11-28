import relations


def importer(fichier):
    """Export LinkedIn envoyé depuis la page (werkzeug FileStorage). Renvoie (ok, message)."""
    if fichier is None or not fichier.filename:
        return False, "Choisis le fichier de ton export LinkedIn."
    donnees = fichier.read(relations.TAILLE_MAX + 1)
    if len(donnees) > relations.TAILLE_MAX:
        return False, "Fichier trop gros (20 Mo maximum)."
    try:
        lues = relations._lire_texte(relations._contenu_csv(fichier.filename, donnees))
    except ValueError as e:
        return False, f"Import impossible : {e}."
    if lues is None or (lues and "Company" not in lues[0]):
        return False, "Ce fichier n'est pas un export des relations LinkedIn (colonnes « First Name », « Company »… absentes)."
    n = relations._fusionner(lues)
    return True, f"{len(lues)} relation(s) lue(s), {n} nouvelle(s) ajoutée(s) (les autres y étaient déjà)."
