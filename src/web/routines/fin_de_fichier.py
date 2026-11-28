from pathlib import Path


def fin_de_fichier(f, n=200):
    try:
        return "\n".join(Path(f).read_text(encoding="utf-8", errors="replace").splitlines()[-n:])
    except Exception:
        return ""
