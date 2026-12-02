"""Passages d'une même boucle (routine lancée N fois d'affilée) : le modèle et LM Studio restent ouverts entre les
passages, seul le dernier referme ce que le script a ouvert.

lmagent.routine (la boucle) donne à chaque passage :
- LMAGENT_BOUCLE        identifiant de la boucle (nom du fichier d'état) ;
- LMAGENT_GARDER_OUVERT "1" pour tous les passages sauf le dernier ;
- LMAGENT_PASSAGE      numéro du passage (1 pour le premier) : premier_passage() (journal moins répétitif).

Un passage qui garde tout ouvert note dans le fichier d'état ce que le script a ouvert (modèle à décharger,
LM Studio ouvert…) ; le passage suivant le reprend à son compte, et le dernier referme le tout.
"""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par boucle.nom
from .fichier import fichier  # noqa: E402,F401
from .garder_ouvert import garder_ouvert  # noqa: E402,F401
from .reprendre import reprendre  # noqa: E402,F401
from .transmettre import transmettre  # noqa: E402,F401
from .environnement import environnement  # noqa: E402,F401
from .nettoyer import nettoyer  # noqa: E402,F401
from .premier_passage import premier_passage  # noqa: E402,F401
