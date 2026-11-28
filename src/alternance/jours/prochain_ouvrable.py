from datetime import timedelta
import jours


def prochain_ouvrable(d, inclus=True):
    if not inclus:
        d += timedelta(days=1)
    while not jours.ouvrable(d):
        d += timedelta(days=1)
    return d
