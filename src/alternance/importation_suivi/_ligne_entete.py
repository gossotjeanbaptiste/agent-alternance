import importation_suivi


def _ligne_entete(lignes):
    """(numéro de la ligne d'en-tête, {position: colonne}) : parmi les premières lignes, celle qui a le plus de
    colonnes reconnues, avec la colonne Entreprise. Lève ValueError si aucune ne convient."""
    meilleure = None
    for n, ligne in enumerate(lignes[:importation_suivi.LIGNES_ENTETE]):
        cols = importation_suivi.colonnes(ligne)
        if "Entreprise" in cols.values() and (meilleure is None or len(cols) > len(meilleure[1])):
            meilleure = (n, cols)
    if meilleure is None:
        raise ValueError("colonne des entreprises introuvable : l'en-tête doit avoir une colonne « Entreprise » "
                         "(ou « Société », « Company », « Employeur »…)")
    return meilleure
