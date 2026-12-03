"""Trouver le site officiel d'une entreprise : domaine deviné d'après son nom, sinon recherche web (DuckDuckGo)."""
from sites.noms import JURIDIQUE  # noqa: F401  (lu par les fonctions du paquet)
from sites.noms import _mots  # noqa: F401  (lu par les fonctions du paquet)
from sites.noms import _mots_nom  # noqa: F401  (lu par les fonctions du paquet)
from sites.noms import _norm  # noqa: F401  (lu par les fonctions du paquet)
from sites.noms import _repere_lieu  # noqa: F401  (lu par les fonctions du paquet)
from sites.noms import ressemble  # noqa: F401  (lu par les fonctions du paquet)
from sites.pages import UA  # noqa: F401  (lu par les fonctions du paquet)
from sites.pages import _racine  # noqa: F401  (lu par les fonctions du paquet)


RECHERCHE = {"bloquee": False, "derniere": 0.0}
ATTENTE_DEVINE_S = 5   # domaine deviné : un vrai site répond en moins d'une seconde

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sites.recherche.nom
from ._bases import _bases  # noqa: E402,F401
from ._ip import _ip  # noqa: E402,F401
from ._page_cite_l_entreprise import _page_cite_l_entreprise  # noqa: E402,F401
from .deviner_site import deviner_site  # noqa: E402,F401
from ._resultats_web import _resultats_web  # noqa: E402,F401
from ._racine_en_france import _racine_en_france  # noqa: E402,F401
from .trouver_site import trouver_site  # noqa: E402,F401
