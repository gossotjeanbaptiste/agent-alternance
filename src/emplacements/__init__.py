"""Où vivent les fichiers personnels (config, données, journaux, export LinkedIn, pièces jointes…).

- Lancé depuis le code source : dans le dossier perso/ du projet (config.json, logs/, linkedin/, pieces_jointes/,
  workspace/, corbeille/, taches/), sauf les données de la routine, dans alternance/donnees/ à côté de leurs modèles.
  Les anciens fichiers posés à la racine du projet y sont rangés tout seuls (ranger_racine).
- Version installée (.exe) : dans %APPDATA%\\LMAgent\\ (jamais touché par l'installeur ni par les mises à jour),
  avec les mêmes sous-dossiers, sauf les données de la routine directement dans donnees/.
- Variable d'environnement LMAGENT_DOSSIER : force un autre dossier (tests, installation portable).

Les fichiers fournis avec l'appli (modèles d'exemple, pages web, logo) restent à côté du code : voir RESSOURCES.
"""
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2]                  # racine du projet (ici src/emplacements/)
INSTALLEE = bool(getattr(sys, "frozen", False))                 # True dans le .exe (PyInstaller)
RESSOURCES = Path(getattr(sys, "_MEIPASS", SOURCE))             # fichiers fournis avec l'appli


# anciens emplacements, à la racine du projet (avant le dossier perso/)
ANCIENS = ("config.json", "logs", "linkedin", "pieces_jointes", "workspace", "corbeille", "taches")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par emplacements.nom
from ._base import _base  # noqa: E402,F401
from .config_agent import config_agent  # noqa: E402,F401
from .donnees import donnees  # noqa: E402,F401
from .dossier import dossier  # noqa: E402,F401
from .ecrire_d_un_coup import ecrire_d_un_coup  # noqa: E402,F401
from .gros_fichiers import gros_fichiers  # noqa: E402,F401
from .modeles import modeles  # noqa: E402,F401
from .ranger_racine import ranger_racine  # noqa: E402,F401
from .ranger_au_demarrage import ranger_au_demarrage  # noqa: E402,F401

BASE, DEPUIS_LE_CODE = _base()
