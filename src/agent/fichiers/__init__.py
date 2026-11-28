"""Outils de fichiers proposés au modèle : seulement dans le workspace et les dossiers autorisés,
rien n'est vraiment supprimé (tout passe par la corbeille), confirmation demandée hors mode automatique."""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.fichiers.nom
from ._safe_path import _safe_path  # noqa: E402,F401
from ._confirm import _confirm  # noqa: E402,F401
from ._to_trash import _to_trash  # noqa: E402,F401
from .list_dir import list_dir  # noqa: E402,F401
from .read_file import read_file  # noqa: E402,F401
from .write_file import write_file  # noqa: E402,F401
from .move_file import move_file  # noqa: E402,F401
from .create_folder import create_folder  # noqa: E402,F401
from .delete_file import delete_file  # noqa: E402,F401
from .disk_space import disk_space  # noqa: E402,F401
