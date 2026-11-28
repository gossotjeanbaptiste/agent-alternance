from email.utils import getaddresses


def _adresses(*valeurs):
    return [a.lower() for _, a in getaddresses([v for v in valeurs if v]) if "@" in a]
