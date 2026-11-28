import io
import importation_suivi


def _lignes_xlsx(donnees):
    """Lignes d'un classeur Excel (.xlsx, .xlsm) : la feuille « Suivi » s'il y en a une, sinon la première dont
    l'en-tête a une colonne Entreprise, sinon la feuille active. Valeurs calculées, pas les formules."""
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(donnees), read_only=True, data_only=True)
    try:
        feuilles = {ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in wb.worksheets}
        actif = wb.active.title if wb.active is not None else next(iter(feuilles), None)
    finally:
        wb.close()
    if "Suivi" in feuilles:
        return feuilles["Suivi"]
    for lignes in feuilles.values():
        try:
            importation_suivi._ligne_entete(lignes)
            return lignes
        except ValueError:
            continue
    return feuilles.get(actif, [])
