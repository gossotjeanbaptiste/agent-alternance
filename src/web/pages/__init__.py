"""Les pages de l'interface (affichage)."""
from flask import Blueprint
from tableau import ADRESSE_A_TROUVER  # noqa: F401  (lu par les fonctions du paquet)
from tableau import PAGE_A_POSTULER  # noqa: F401  (lu par les fonctions du paquet)
from chemins import LOGS  # noqa: F401  (lu par les fonctions du paquet)


pages = Blueprint("pages", __name__)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par pages.nom
from .assistant import assistant  # noqa: E402,F401
from .connexion import connexion  # noqa: E402,F401
from .accueil import accueil  # noqa: E402,F401
from .suivi import suivi  # noqa: E402,F401
from .page_rapport import page_rapport  # noqa: E402,F401
from .imprimer_rapport import imprimer_rapport  # noqa: E402,F401
from .page_parametres import page_parametres  # noqa: E402,F401
from .lignes_a_postuler import lignes_a_postuler  # noqa: E402,F401
from .postuler import postuler  # noqa: E402,F401
from .ecartees import ecartees  # noqa: E402,F401
from .page_routines import page_routines  # noqa: E402,F401
from .tour import tour  # noqa: E402,F401
from .linkedin import linkedin  # noqa: E402,F401
from .journal import journal  # noqa: E402,F401
from .faq import faq  # noqa: E402,F401
