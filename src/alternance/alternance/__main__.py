"""python src\\alternance\\alternance : lance alternance (comme avant python src\\alternance\\alternance.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # src/alternance
from alternance import main  # noqa: E402

if __name__ == "__main__":
    main()
