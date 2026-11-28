"""Navigateurs installés sur ce PC, proposés quand Google Chrome est absent (formulaire La Bonne Alternance).

Ceux bâtis sur Chromium (Edge, Brave, Vivaldi, Opera, Opera GX) se pilotent comme Chrome et acceptent l'extension
LMAgent : le formulaire y est prérempli.
Les autres (Firefox, navigateur par défaut) ouvrent seulement la page : la lettre est copiée, à coller à la main."""
import subprocess  # noqa: F401  (lu par les fonctions du paquet)
import webbrowser  # noqa: F401  (lu par les fonctions du paquet)

DEFAUT = "defaut"
# clé : (nom affiché, chemins sous Program Files / Program Files (x86) / AppData\Local, bâti sur Chromium)
NAVIGATEURS = {
    "edge": ("Microsoft Edge", [r"Microsoft\Edge\Application\msedge.exe"], True),
    "brave": ("Brave", [r"BraveSoftware\Brave-Browser\Application\brave.exe"], True),
    "vivaldi": ("Vivaldi", [r"Vivaldi\Application\vivaldi.exe"], True),
    "opera": ("Opera", [r"Programs\Opera\opera.exe", r"Opera\opera.exe"], True),
    "operagx": ("Opera GX", [r"Programs\Opera GX\opera.exe", r"Opera GX\opera.exe"], True),
    "firefox": ("Mozilla Firefox", [r"Mozilla Firefox\firefox.exe"], False),
}


# début du ProgId Windows du navigateur par défaut -> clé (le plus long d'abord : « Opera GX » avant « Opera »)
PROGID = [("Opera GX", "operagx"), ("MSEdge", "edge"), ("Brave", "brave"), ("Vivaldi", "vivaldi"),
          ("Opera", "opera"), ("Firefox", "firefox"), ("ChromeHTML", "chrome")]

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par chrome.navigateurs.nom
from ._bases import _bases  # noqa: E402,F401
from .chemin import chemin  # noqa: E402,F401
from .par_defaut import par_defaut  # noqa: E402,F401
from .installes import installes  # noqa: E402,F401
from .nom import nom  # noqa: E402,F401
from .chromium import chromium  # noqa: E402,F401
from .reel import reel  # noqa: E402,F401
from .pour_extension import pour_extension  # noqa: E402,F401
from .page_extensions import page_extensions  # noqa: E402,F401
from .ouvrir_page import ouvrir_page  # noqa: E402,F401
