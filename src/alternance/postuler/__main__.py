"""python src\\alternance\\postuler : lance postuler (comme avant python src\\alternance\\postuler.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # src/alternance
from postuler import main  # noqa: E402

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrompu : ce qui a été répondu est enregistré.")
