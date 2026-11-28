"""Bouton « ✍️ Écrire ce qui manque » de la page À postuler : la lettre et, pour le formulaire La Bonne Alternance,
les réponses aux trois questions, rédigées par le modèle (la tour, sinon ce PC) puis le modèle est déchargé."""
import threading
import chemins  # noqa: F401  (rend les modules d'alternance importables)
import routines  # noqa: F401  (lu par les fonctions du paquet)
from tableau import A_POSTULER  # noqa: F401  (lu par les fonctions du paquet)
from tableau import Suivi  # noqa: F401  (lu par les fonctions du paquet)


VERROU = threading.Lock()   # une seule rédaction à la fois (le modèle ne sert qu'une demande)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par redaction.nom
from .manque import manque  # noqa: E402,F401
from ._rediger import _rediger  # noqa: E402,F401
from ._apres_redaction import _apres_redaction  # noqa: E402,F401
from .ecrire_ce_qui_manque import ecrire_ce_qui_manque  # noqa: E402,F401
