from pathlib import Path
import os
import emplacements


def gros_fichiers(nom):
    """Gros fichiers téléchargés (OpenVINO et son modèle, ~5 Go) : %LOCALAPPDATA%\\LMAgent\\<nom>, jamais dans le
    profil itinérant (Roaming) ni dans le projet ; sous LMAGENT_DOSSIER quand il est forcé (tests)."""
    if os.environ.get("LMAGENT_DOSSIER"):
        return emplacements.BASE / nom
    return Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local") / "LMAgent" / nom
