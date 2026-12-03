"""Bouton « ✍️ Écrire ce qui manque » de la page À postuler : la lettre et, pour le formulaire La Bonne Alternance,
les réponses aux trois questions, rédigées par le modèle (la tour, sinon ce PC) puis le modèle est déchargé.
Aussi « 🔁 Régénérer un brouillon » : candidature par mail dont le brouillon est introuvable, réécrite et redéposée."""
import threading
import chemins  # noqa: F401  (rend les modules d'alternance importables)
import routines  # noqa: F401  (lu par les fonctions du paquet)
from tableau import A_POSTULER  # noqa: F401  (lu par les fonctions du paquet)
from tableau import ADRESSE_A_TROUVER
from tableau import Suivi  # noqa: F401  (lu par les fonctions du paquet)


STATUTS_BROUILLON = ("Brouillon", ADRESSE_A_TROUVER)   # candidatures par mail : « Régénérer un brouillon »
VERROU = threading.Lock()   # une seule rédaction à la fois (le modèle ne sert qu'une demande)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par redaction.nom
from .manque import manque  # noqa: E402,F401
from ._rediger import _rediger  # noqa: E402,F401
from ._apres_redaction import _apres_redaction  # noqa: E402,F401
from .ecrire_ce_qui_manque import ecrire_ce_qui_manque  # noqa: E402,F401
from ._regenerer import _regenerer  # noqa: E402,F401
from .regenerer_brouillon import regenerer_brouillon  # noqa: E402,F401
