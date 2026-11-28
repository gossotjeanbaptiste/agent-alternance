"""Installation de ce qu'il faut pour le NPU Intel : OpenVINO Model Server (OVMS, ~110 Mo, empreinte SHA-256 vérifiée)
et le modèle au format NPU (~5 Go, réglage « modele_npu »), dans %LOCALAPPDATA%\\LMAgent\\openvino.
Faite une fois, la première fois que le NPU sert (réglage « npu_installation_auto »)."""


VERSION_OVMS = "2026.4.1"
URL_OVMS = (f"https://github.com/openvinotoolkit/model_server/releases/download/v{VERSION_OVMS}/"
            f"ovms_windows_{VERSION_OVMS}_python_off.zip")
MODELE_NPU = "OpenVINO/Qwen3-8B-int4-cw-ov"
# Le NPU travaille avec des tailles fixées à la compilation : consigne max (jetons) et réponse min réservée.
CONSIGNE_MAX = 4096
REPONSE_MIN = 1024

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.npu_installation.nom
from .dossier import dossier  # noqa: E402,F401
from .exe import exe  # noqa: E402,F401
from .modele import modele  # noqa: E402,F401
from .dossier_modele import dossier_modele  # noqa: E402,F401
from .installe import installe  # noqa: E402,F401
from ._telecharger import _telecharger  # noqa: E402,F401
from .installer_ovms import installer_ovms  # noqa: E402,F401
from .installer_modele import installer_modele  # noqa: E402,F401
from .regler_graphe import regler_graphe  # noqa: E402,F401
from .installer import installer  # noqa: E402,F401
