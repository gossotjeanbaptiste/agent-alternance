"""Routine « Réponses La Bonne Alternance » : pour chaque candidature « À postuler (La Bonne Alternance) » du tableau,
écrit ce qui manque — les réponses aux trois questions du formulaire et, s'il le faut, la lettre — avec le modèle
(la tour, sinon ce PC). Rien n'est envoyé : tout s'affiche ensuite sur la page « À postuler ».

    python lmagent.py --routine reponses [--essai]      (ou bouton dans la page Routines de l'interface)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # modules de la routine (src/alternance)
import commun  # noqa: E402
import reponses  # noqa: E402
from commun import say  # noqa: E402
from tableau import LBA, Suivi  # noqa: E402


# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par reponses_lba.nom
from ._ecrire_tout import _ecrire_tout  # noqa: E402,F401
from .main import main  # noqa: E402,F401
