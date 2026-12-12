"""Données données au modèle pour rédiger le rapport : profil, bilan chiffré, réponses, relances, à postuler,
activité des routines. Listes plafonnées pour tenir dans la mémoire du modèle (~9B, contexte limité)."""
from suivi_donnees import EN_ATTENTE  # noqa: F401  (lu par les fonctions du paquet)
from tableau import PAGE_A_POSTULER  # noqa: F401  (lu par les fonctions du paquet)

MAX_LIGNES = 30          # entreprises par liste
MAX_PROFIL = 1500        # caractères du profil
MAX_REPONSE = 250        # caractères de chaque « Dernière réponse »

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapport.contexte_ia.nom
from ._d import _d  # noqa: E402,F401
from ._profil import _profil  # noqa: E402,F401
from ._journal import _journal  # noqa: E402,F401
from ._envoyees import _envoyees  # noqa: E402,F401
from .contexte import contexte  # noqa: E402,F401
