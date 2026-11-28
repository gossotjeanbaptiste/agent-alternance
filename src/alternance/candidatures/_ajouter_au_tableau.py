from datetime import date
import commun


def _ajouter_au_tableau(suivi, o, statut, notes):
    """Nouvelle ligne du tableau de suivi ; entreprise de la feuille « À contacter » marquée traitée."""
    suivi.add(**{"Date ajout": date.today(), "Entreprise": o["entreprise"], "Poste": o.get("poste"),
                 "Lieu": o.get("lieu"), "Source": o.get("source"), "Lien": o.get("lien"),
                 "Contact": o.get("contact"), "Email": o.get("email"),
                 "Téléphone": o.get("telephone", ""), "Statut": statut,
                 "Nb relances": 0, "Notes": " | ".join(notes)})
    if "_ligne" in o and o["_ligne"][2] is not None and not commun.ESSAI:
        ws, ligne, col = o["_ligne"]
        ws.cell(ligne, col + 1, f"oui ({date.today():%d/%m})")
