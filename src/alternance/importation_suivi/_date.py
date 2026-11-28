from datetime import date, datetime
import importation_suivi


def _date(valeur):
    """Date d'une case (date, date et heure, texte « 15/11/2026 », « 2026-11-15 »…), ou None si illisible."""
    if isinstance(valeur, datetime):
        return valeur.date()
    if isinstance(valeur, date):
        return valeur
    texte = str(valeur or "").strip()
    for f in importation_suivi.FORMATS_DATE:
        try:
            return datetime.strptime(texte, f).date()
        except ValueError:
            continue
    return None
