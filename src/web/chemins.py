"""Chemins du projet ; rend importables les modules de l'agent et de la routine d'alternance."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]   # dossier lm_agent (src/web/chemins.py -> lm_agent)
ALT = ROOT / "src" / "alternance"   # scripts et modules de la routine

for p in (ALT, ROOT / "src"):
    if str(p) not in sys.path:
        sys.path.insert(1, str(p))

import emplacements  # noqa: E402

LOGS = emplacements.dossier("logs")   # dossier du projet, ou %APPDATA%\LMAgent\logs pour la version installée
