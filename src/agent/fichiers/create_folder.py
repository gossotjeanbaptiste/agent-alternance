from agent import fichiers


def create_folder(path: str) -> str:
    p = fichiers._safe_path(path)
    p.mkdir(parents=True, exist_ok=True)
    return f"Dossier prêt : {p}"
