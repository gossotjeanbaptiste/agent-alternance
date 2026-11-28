"""Choix du moteur de LM Studio selon la carte graphique : NVIDIA -> CUDA le plus récent, AMD / Intel -> Vulkan,
sinon processeur."""


FAMILLES = {"nvidia": "cuda", "cuda": "cuda", "amd": "vulkan", "intel": "vulkan", "vulkan": "vulkan"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.moteur.nom
from .cartes_graphiques import cartes_graphiques  # noqa: E402,F401
from .type_gpu import type_gpu  # noqa: E402,F401
from ._version import _version  # noqa: E402,F401
from ._cuda import _cuda  # noqa: E402,F401
from ._moteurs_installes import _moteurs_installes  # noqa: E402,F401
from ._telecharger_cuda_recent import _telecharger_cuda_recent  # noqa: E402,F401
from ._famille_voulue import _famille_voulue  # noqa: E402,F401
from .choisir_moteur import choisir_moteur  # noqa: E402,F401
