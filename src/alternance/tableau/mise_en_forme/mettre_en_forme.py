from tableau import mise_en_forme


def mettre_en_forme(suivi):
    from openpyxl.styles import Font, PatternFill
    from openpyxl.utils import get_column_letter
    ws = suivi.ws
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E78")
    for col, i in suivi.h.items():
        L = get_column_letter(i + 1)
        ws.column_dimensions[L].width = mise_en_forme.LARGEURS.get(col, 14)
        if col.startswith("Date") or col in ("Dernière action", "Relance prévue"):
            for r in range(2, ws.max_row + 1):
                ws[f"{L}{r}"].number_format = "DD/MM/YYYY"
    for row in suivi.rows():
        st = suivi.get(row, "Statut")
        if st in mise_en_forme.STATUTS:
            row[suivi.h["Statut"]].fill = PatternFill("solid", fgColor=mise_en_forme.STATUTS[st])
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    mise_en_forme._liste_des_statuts(suivi)
