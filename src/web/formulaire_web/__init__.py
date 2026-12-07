"""Bouton « 🧾 Ouvrir le formulaire prérempli » de la page À postuler (candidatures La Bonne Alternance, et formulaire
du site d'une entreprise : toujours dans la fenêtre Chrome pilotée, l'extension n'y agit qu'au clic sur son icône) :
la lettre, les réponses et le CV de la candidature sont mis dans le formulaire du site, dans Chrome.
Deux façons (réglage « la_bonne_alternance.ouverture ») : l'extension LMAgent dans le Chrome habituel
(extension_lba.py), ou une fenêtre Chrome à part pilotée par LMAgent (formulaire_lba_chrome.py).
Chrome absent du PC : la page demande dans quel navigateur ouvrir (chrome/navigateurs/) ; Edge, Brave… sont
pilotés comme Chrome, Firefox et le navigateur par défaut ouvrent seulement la fiche (lettre copiée)."""
import chemins  # noqa: F401  (rend les modules d'alternance importables)
from tableau import LBA  # noqa: F401  (lu par les fonctions du paquet)
from tableau import FORMULAIRE  # noqa: F401  (lu par les fonctions du paquet)
from tableau import Suivi  # noqa: F401  (lu par les fonctions du paquet)

EXTENSION = "mon Chrome (extension LMAgent)"

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par formulaire_web.nom
from ._donnees import _donnees  # noqa: E402,F401
from ._lien_formulaire import _lien_formulaire  # noqa: E402,F401
from ._ouvrir_dans import _ouvrir_dans  # noqa: E402,F401
from ._ouvrir_dans_chrome import _ouvrir_dans_chrome  # noqa: E402,F401
from ._completer_message import _completer_message  # noqa: E402,F401
from .ouvrir_formulaire import ouvrir_formulaire  # noqa: E402,F401
