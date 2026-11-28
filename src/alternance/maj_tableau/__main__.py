"""python src\\alternance\\maj_tableau : lance maj_tableau (comme avant python src\\alternance\\maj_tableau.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # src/alternance
from maj_tableau import main  # noqa: E402

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrompu : les réponses déjà données sont enregistrées.")
