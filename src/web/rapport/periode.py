from datetime import date
from datetime import timedelta
import rapport


def periode(args):
    """(debut, fin, cle) : du … au … si les deux dates sont valides, sinon les N derniers jours (30 par défaut)."""
    aujourd_hui = date.today()
    du, au = rapport._date(args.get("du")), rapport._date(args.get("au"))
    if du and au:
        return (min(du, au), max(du, au), "dates")
    jours = str(args.get("jours") or "30")
    if jours not in dict(rapport.PERIODES):
        jours = "30"
    if jours == "0":
        return rapport.DEBUT_DE_TOUT, aujourd_hui, "0"
    return aujourd_hui - timedelta(days=int(jours) - 1), aujourd_hui, jours
