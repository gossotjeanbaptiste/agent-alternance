"""Affichage du rapport rédigé par le modèle : Markdown simple (titres, listes, gras, italique) -> HTML sûr.
Le texte est échappé d'abord : rien de ce qu'écrit le modèle ne peut devenir du code dans la page."""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.rendu.nom
from ._en_ligne import _en_ligne  # noqa: E402,F401
from .en_html import en_html  # noqa: E402,F401
