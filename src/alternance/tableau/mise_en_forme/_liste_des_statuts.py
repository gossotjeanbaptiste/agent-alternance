from tableau import mise_en_forme


def _liste_des_statuts(suivi):
    """Liste déroulante des statuts : lue dans une feuille cachée « Statuts »
    (écrite en toutes lettres dans la règle, elle dépasserait la limite de 255 caractères d'Excel)."""
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation
    if "Statuts" in suivi.wb.sheetnames:
        del suivi.wb["Statuts"]
    st = suivi.wb.create_sheet("Statuts")
    for s in mise_en_forme.STATUTS:
        st.append([s])
    st.sheet_state = "hidden"
    L = get_column_letter(suivi.h["Statut"] + 1)
    suivi.ws.data_validations.dataValidation = []
    dv = DataValidation(type="list", formula1=f"Statuts!$A$1:$A${len(mise_en_forme.STATUTS)}", allow_blank=True)
    dv.add(f"{L}2:{L}2000")
    suivi.ws.add_data_validation(dv)
