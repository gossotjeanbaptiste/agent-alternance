import re
import unicodedata
from tableau import texte


def cle_lieu(lieu):
    """Ville d'une adresse, comparable : « 12 rue X 69003 Lyon Cedex » -> « lyon », « Lyon (69) » -> « lyon ».
    "" si l'adresse est inconnue."""
    s = unicodedata.normalize("NFKD", texte.ville(lieu)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)
