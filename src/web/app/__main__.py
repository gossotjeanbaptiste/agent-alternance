"""python src\\web\\app : lance l'interface (comme python lmagent.py, sans la mise à jour automatique)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # src/web
import app  # noqa: E402

app.lancer_interface()
