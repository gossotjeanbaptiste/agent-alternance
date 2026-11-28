"""Ce qui peut faire tourner le modèle sur ce PC : carte graphique dédiée, NPU Intel, carte graphique du processeur.

Le nom seul départage une carte dédiée d'une carte intégrée :
- NVIDIA : toujours dédiée (GeForce, RTX, Quadro…) ;
- AMD : dédiée si « RX », « Radeon Pro », « Radeon VII »… (« AMD Radeon(TM) Graphics », « Radeon 780M » : intégrées) ;
- Intel : dédiée si « Arc A770 », « Arc B580 », « Arc Pro A60 »… (« Intel(R) Arc(TM) Graphics » des Core Ultra,
  « Arc 140V », « Iris Xe », « UHD » : intégrées).
"""
import re
import subprocess  # noqa: F401  (lu par les fonctions du paquet)


DEDIEE_AMD = re.compile(r"\bRX\s?\d|Radeon\s+Pro|Radeon\s+VII|FirePro|Instinct", re.I)
DEDIEE_INTEL = re.compile(r"Arc(\(TM\))?\s+(Pro\s+)?[AB]\d{2,3}\b", re.I)
INTEGREE = re.compile(r"intel|amd|radeon", re.I)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.materiel.nom
from .est_dediee import est_dediee  # noqa: E402,F401
from .est_integree import est_integree  # noqa: E402,F401
from .carte_dediee import carte_dediee  # noqa: E402,F401
from .carte_integree import carte_integree  # noqa: E402,F401
from .npu_intel import npu_intel  # noqa: E402,F401
