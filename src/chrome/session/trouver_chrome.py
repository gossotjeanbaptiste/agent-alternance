from pathlib import Path
import os


def trouver_chrome():
    """Chemin de chrome.exe (installation pour tous ou pour l'utilisateur), ou None."""
    for base in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)"), os.environ.get("LOCALAPPDATA")):
        if base:
            exe = Path(base) / "Google" / "Chrome" / "Application" / "chrome.exe"
            if exe.exists():
                return exe
    return None
