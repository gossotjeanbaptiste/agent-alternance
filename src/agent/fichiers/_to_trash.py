from datetime import datetime
from pathlib import Path
import agent
import shutil


def _to_trash(path: Path) -> Path:
    """Déplace un fichier/dossier dans corbeille/ au lieu de le supprimer."""
    dest = agent.CORBEILLE / f"{datetime.now():%Y%m%d-%H%M%S}_{path.name}"
    shutil.move(str(path), str(dest))
    return dest
