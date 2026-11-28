import re
import mails


def adresses(cellule):
    """Adresses valides d'une case « Email » (plusieurs adresses séparées par « ; », « , » ou des espaces),
    en minuscules, sans doublon, dans l'ordre : « rh@a.fr; Marc@a.fr » -> ["rh@a.fr", "marc@a.fr"]."""
    vues = [a for a in re.split(r"[;,\s]+", str(cellule or "").strip().lower()) if mails.est_adresse(a)]
    return list(dict.fromkeys(vues))
