from datetime import date, datetime


def _valeur(v):
    """Case lue -> valeur propre : texte sans espaces autour, nombre entier sans « .0 » (téléphone, compteur lu
    comme nombre), date gardée ; vide -> ""."""
    if v is None:
        return ""
    if isinstance(v, (date, datetime)):
        return v
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()
