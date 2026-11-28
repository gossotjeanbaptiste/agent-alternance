import csv
import refus


def lire():
    try:
        with open(refus.FICHIER, encoding="utf-8-sig", newline="") as f:
            return {refus.cle(l): {c: l.get(c) or "" for c in refus.COLS} for l in csv.DictReader(f, delimiter=";")}
    except FileNotFoundError:
        return {}
