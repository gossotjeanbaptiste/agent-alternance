"""Carte graphique de la tour déjà occupée (un jeu…) ? Lecture seule, par nvidia-smi via SSH."""
from tour import T  # noqa: F401  (lu par les fonctions du paquet)
from tour import _print  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par tour.gpu.nom
from .lire_gpu import lire_gpu  # noqa: E402,F401
from .analyser_nvidia_smi import analyser_nvidia_smi  # noqa: E402,F401
from .gpu_occupe import gpu_occupe  # noqa: E402,F401
