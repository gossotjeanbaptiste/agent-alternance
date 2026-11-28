from datetime import date
import suivi_donnees
import rapport


def generer(args, lignes=None):
    debut, fin, cle = rapport.periode(args)
    lignes = suivi_donnees.lire() if lignes is None else lignes
    if cle == "0":   # « depuis le début » : première date connue du tableau
        dates = [l.get(c) for l in lignes for c in ("Date ajout", "Date envoi") if l.get(c)]
        debut = min(dates) if dates else fin
    return {"debut": debut, "fin": fin, "cle": cle, "genere": date.today(),
            "t": rapport.bilan.resumer(lignes, debut, fin), "j": rapport.journal.resumer(debut, fin),
            "ecartees": rapport.ecartees(debut, fin), "lignes": lignes}
