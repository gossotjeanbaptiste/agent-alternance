import shutil
from agent import fichiers


def move_file(source: str, destination: str) -> str:
    src, dst = fichiers._safe_path(source), fichiers._safe_path(destination)
    if not src.exists():
        return f"Introuvable : {src}"
    if dst.is_dir():
        dst = dst / src.name
    if dst.exists():
        return f"La destination existe déjà : {dst}"
    if not fichiers._confirm(f"Déplacer {src} -> {dst}"):
        return "Refusé par l'utilisateur."
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dst))
    return f"Déplacé : {src} -> {dst}"
