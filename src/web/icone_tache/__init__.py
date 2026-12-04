"""Icône de la zone de notification (près de l'horloge) : montre que LMAgent tourne, permet de l'ouvrir ou de le quitter."""
import os  # noqa: F401  (lu par les fonctions du paquet)
import threading  # noqa: F401  (lu par les fonctions du paquet)
import webbrowser  # noqa: F401  (lu par les fonctions du paquet)

ICONE = {"objet": None}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par icone_tache.nom
from .demarrer import demarrer  # noqa: E402,F401
from .arreter import arreter  # noqa: E402,F401
from .quitter import quitter  # noqa: E402,F401
from .notifier import notifier  # noqa: E402,F401
