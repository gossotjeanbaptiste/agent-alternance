from datetime import datetime
from agent import fichiers


# --- Outils ------------------------------------------------------------------
def list_dir(path: str = ".") -> str:
    p = fichiers._safe_path(path)
    rows = []
    for c in sorted(p.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower())):
        st = c.stat()
        date = datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d")
        if c.is_dir():
            rows.append(f"[D] {c.name}/  (modifié {date})")
        else:
            rows.append(f"[F] {c.name}  {st.st_size/1024:.0f} Ko  (modifié {date})")
    if len(rows) > 300:
        rows = rows[:300] + [f"... et {len(rows) - 300} autres"]
    return f"{p}\n" + ("\n".join(rows) or "(dossier vide)")
