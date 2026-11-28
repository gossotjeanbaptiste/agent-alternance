from pathlib import Path
from chrome import navigateurs


def chemin(cle):
    """Chemin de l'exe du navigateur cle, ou None s'il n'est pas installé."""
    if cle not in navigateurs.NAVIGATEURS:
        return None
    for base in navigateurs._bases():
        for relatif in navigateurs.NAVIGATEURS[cle][1]:
            exe = Path(base) / relatif
            if exe.exists():
                return exe
    return None
