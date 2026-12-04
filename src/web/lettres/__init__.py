"""Lettres des candidatures « À postuler » (brouillons, mis en cache 5 min, puis relus en arrière-plan) et réponses du formulaire."""
import threading
import chemins  # noqa: F401
from tableau import cle_lieu  # noqa: F401  (lu par les fonctions du paquet)
from tableau import ville  # noqa: F401  (lu par les fonctions du paquet)


CACHE = {"quand": 0, "lettres": {}, "signature": "", "note": None, "en_fond": False}
VERROU = threading.Lock()   # une seule lecture des brouillons à la fois

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par lettres.nom
from ._outlook_ferme import _outlook_ferme  # noqa: E402,F401
from ._relire import _relire  # noqa: E402,F401
from .relire_en_fond import relire_en_fond  # noqa: E402,F401
from .lettres_et_signature import lettres_et_signature  # noqa: E402,F401
from .supprimer_brouillons import supprimer_brouillons  # noqa: E402,F401
from .readresser_brouillons import readresser_brouillons  # noqa: E402,F401
from .site_ou_recherche import site_ou_recherche  # noqa: E402,F401
from .recherche_contact import recherche_contact  # noqa: E402,F401
from .lettre_sans_destinataire import lettre_sans_destinataire  # noqa: E402,F401
from ._completer_a_trouver import _completer_a_trouver  # noqa: E402,F401
from ._completer_candidature import _completer_candidature  # noqa: E402,F401
from .ajouter_lettres import ajouter_lettres  # noqa: E402,F401
