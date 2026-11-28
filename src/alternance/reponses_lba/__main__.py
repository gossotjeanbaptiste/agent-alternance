"""python src\\alternance\\reponses_lba : lance reponses_lba (comme avant python src\\alternance\\reponses_lba.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # src/alternance
from reponses_lba import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main("--essai" in sys.argv))
