from agent import fichiers


def write_file(path: str, content: str) -> str:
    p = fichiers._safe_path(path)
    if not fichiers._confirm(f"Écrire {len(content)} caractères dans {p}"):
        return "Refusé par l'utilisateur."
    note = ""
    if p.exists():
        note = f" (ancienne version sauvegardée dans {fichiers._to_trash(p).name})"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"Fichier écrit : {p}{note}"
