from pathlib import Path
import os
import emplacements


def _base():
    force = os.environ.get("LMAGENT_DOSSIER")
    if force:
        return Path(force), False
    if emplacements.INSTALLEE:
        return Path(os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming") / "LMAgent", False
    return emplacements.SOURCE / "perso", True
