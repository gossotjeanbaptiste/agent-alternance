import importation_adresses


def _colonnes(entete):
    """{colonne lue (ligne, entreprise, email, page, envoye): position} d'après les noms de l'en-tête ; une colonne
    n'est prise qu'une fois (la première)."""
    norm = importation_adresses.importation_suivi._norm_entete
    connus = {norm(nom): col for col, noms in importation_adresses.COLONNES.items() for nom in [col, *noms]}
    res = {}
    for i, texte in enumerate(entete):
        col = connus.get(norm(texte))
        if col and col not in res:
            res[col] = i
    return res
