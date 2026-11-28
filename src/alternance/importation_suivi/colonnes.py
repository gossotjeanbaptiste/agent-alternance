import importation_suivi


def colonnes(entete):
    """{position: colonne de LMAgent} des en-têtes reconnus ; une colonne de LMAgent n'est prise qu'une fois (la
    première), les autres en-têtes iront dans Notes."""
    connus = {}
    for col, noms in importation_suivi.SYNONYMES.items():
        for nom in [col, *noms]:
            connus.setdefault(importation_suivi._norm_entete(nom), col)
    res, pris = {}, set()
    for i, texte in enumerate(entete):
        col = connus.get(importation_suivi._norm_entete(texte))
        if col and col not in pris:
            res[i] = col
            pris.add(col)
    return res
