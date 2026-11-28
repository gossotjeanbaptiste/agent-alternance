import csv
import io


def _lignes(sortie):
    return [l for l in csv.reader(io.StringIO(sortie or "")) if l]
