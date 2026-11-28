from datetime import date
from rapport import journal


def fichiers(debut, fin):
    """Journaux du jour compris entre debut et fin (dates incluses), du plus ancien au plus récent."""
    if not journal.LOGS.exists():
        return []
    trouves = []
    for f in journal.LOGS.glob("*.log"):
        m = journal.FICHIER.match(f.name)
        if m:
            jour = date(*map(int, m.groups()))
            if debut <= jour <= fin:
                trouves.append((jour, f))
    return sorted(trouves)
