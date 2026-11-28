from pathlib import Path
import os


def P(p):
    """Chemin avec ~ développé."""
    return Path(os.path.expanduser(p))
