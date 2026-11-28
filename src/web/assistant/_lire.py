import json


# --- lecture / écriture des configs --------------------------------------------------------------
def _lire(f):
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return None
