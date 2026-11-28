from pathlib import Path
import agent
import os


# --- Sécurité ----------------------------------------------------------------
def _safe_path(p: str) -> Path:
    """Chemin relatif -> workspace. Chemin absolu -> doit être dans un dossier autorisé."""
    path = Path(os.path.expanduser(p))
    path = (path if path.is_absolute() else agent.WORKSPACE / path).resolve()
    if not any(path == a or a in path.parents for a in agent.ALLOWED):
        raise PermissionError(
            f"Accès refusé : {path}. Dossiers autorisés : {', '.join(map(str, agent.ALLOWED))}")
    return path
