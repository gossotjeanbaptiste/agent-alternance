import importation_suivi


def convertir(lignes):
    """Lignes d'un autre tableau (en-tête compris, n'importe où dans les premières lignes) -> (lignes au format de
    LMAgent, nombre de lignes sans nom d'entreprise laissées de côté)."""
    n, cols = importation_suivi._ligne_entete(lignes)
    entete = [str(x or "").strip() for x in lignes[n]]
    res, sans_nom = [], 0
    for valeurs in lignes[n + 1:]:
        if not any(str(x or "").strip() for x in valeurs):
            continue                                        # ligne vide
        ligne = importation_suivi._ligne_lmagent(entete, cols, valeurs)
        if ligne is None:
            sans_nom += 1
        else:
            res.append(ligne)
    return res, sans_nom
