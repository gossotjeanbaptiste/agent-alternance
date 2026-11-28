"""Lanceur de LMAgent gardé à la racine (tâches planifiées, raccourcis) : fait comme « python src » (code dans src/)."""
import runpy
from pathlib import Path

if __name__ == "__main__":      # importé par erreur : ne lance rien
    runpy.run_path(str(Path(__file__).resolve().parent / "src"), run_name="__main__")
