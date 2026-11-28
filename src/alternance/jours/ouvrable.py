import jours


def ouvrable(d):
    return d.weekday() < 5 and d not in jours.feries(d.year)
