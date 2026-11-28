from agent import fichiers


def read_file(path: str) -> str:
    text = fichiers._safe_path(path).read_text(encoding="utf-8", errors="replace")
    return text[:20000] + ("\n...[tronqué]" if len(text) > 20000 else "")
