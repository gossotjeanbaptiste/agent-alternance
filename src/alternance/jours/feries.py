from datetime import date
from datetime import timedelta
import jours


def feries(y):
    p = jours._paques(y)
    j = {date(y, 1, 1), date(y, 5, 1), date(y, 5, 8), date(y, 7, 14), date(y, 8, 15),
         date(y, 11, 1), date(y, 11, 11), date(y, 12, 25),
         p + timedelta(days=1), p + timedelta(days=39), p + timedelta(days=50)}
    if jours.CFG.get("jours_feries_alsace"):
        j |= {p - timedelta(days=2), date(y, 12, 26)}
    return j
