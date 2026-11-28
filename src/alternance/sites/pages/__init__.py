"""Lecture d'une page web (comme un navigateur) et domaine d'une adresse de site."""

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/124.0 Safari/537.36", "Accept-Language": "fr-FR,fr;q=0.9"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sites.pages.nom
from ._lire import _lire  # noqa: E402,F401
from ._racine import _racine  # noqa: E402,F401
