import agent
from agent import fichiers


def delete_file(path: str) -> str:
    p = fichiers._safe_path(path)
    if not p.exists():
        return f"Introuvable : {p}"
    if p in agent.ALLOWED:
        return "Interdit : impossible de supprimer un dossier racine autorisé."
    if not fichiers._confirm(f"Mettre à la corbeille : {p}"):
        return "Refusé par l'utilisateur."
    return f"Mis à la corbeille (récupérable) : {fichiers._to_trash(p)}"
