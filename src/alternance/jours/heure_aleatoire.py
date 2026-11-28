from datetime import datetime
from datetime import timedelta
import random
import jours


def heure_aleatoire(jour):
    h, m = map(int, jours.CFG["heure_envoi_relance"].split(":"))
    base = datetime(jour.year, jour.month, jour.day, h, m)
    return base + timedelta(minutes=random.randint(0, jours.CFG["fenetre_aleatoire_minutes"] - 1),
                            seconds=random.randint(0, 59))
