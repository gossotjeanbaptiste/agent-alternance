import re


def _propre(nom):
    """« Vortalis. » -> « Vortalis » ; « PIXELMONT FRANCE » -> « Pixelmont France »."""
    nom = re.sub(r"\s+", " ", str(nom or "")).strip(" .–-|")
    return nom.title() if nom.isupper() else nom
