from datetime import date
import importation_adresses


def _appliquer(s, row, email, t):
    """Note l'adresse email (déjà vérifiée) sur la ligne row : statut « Brouillon » (adresse à mettre dans le
    brouillon avant l'envoi), ou « Candidaté (mail) » avec date d'envoi et relance prévue si t dit « envoyé : oui ».
    La page où figure l'adresse va dans Notes."""
    from jours import date_relance
    s.set(row, "Email", email)
    if t["envoye"]:
        aujourd_hui = date.today()
        s.set(row, "Statut", importation_adresses.tableau.MAIL)
        s.set(row, "Date envoi", aujourd_hui)
        s.set(row, "Dernière action", aujourd_hui)
        s.set(row, "Relance prévue", date_relance(aujourd_hui))
    else:
        s.set(row, "Statut", "Brouillon")
    note = f"Adresse trouvée ({date.today():%d/%m/%Y})" + (f" : {t['page']}" if t["page"] else "")
    notes = str(s.get(row, "Notes") or "").strip()
    s.set(row, "Notes", f"{notes} | {note}" if notes else note)
