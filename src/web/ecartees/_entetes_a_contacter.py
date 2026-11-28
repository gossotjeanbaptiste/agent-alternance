import ecartees


def _entetes_a_contacter(s):
    """Feuille « À contacter » du tableau s (créée si besoin), avec toutes ses colonnes : {colonne: indice}."""
    if s.ac is None:
        s.ac = s.wb.create_sheet("À contacter")
    entetes = {c.value: i for i, c in enumerate(s.ac[1]) if c.value}
    for col in ecartees.COLS_A_CONTACTER:          # colonnes manquantes (ancien tableau, feuille vide)
        if col not in entetes:
            entetes[col] = len(entetes)
            s.ac.cell(1, entetes[col] + 1, col)
    return entetes
