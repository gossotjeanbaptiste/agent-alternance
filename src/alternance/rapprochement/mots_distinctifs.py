from collections import Counter
import rapprochement


def mots_distinctifs(entreprises):
    """{entreprise normalisée: mots qui n'appartiennent qu'à elle dans le tableau}."""
    par_entreprise = {rapprochement.norm(e): set(rapprochement.mots_du_nom(e)) for e in entreprises if e}
    compte = Counter(m for mots in par_entreprise.values() for m in mots)
    return {e: {m for m in mots if compte[m] == 1} for e, mots in par_entreprise.items()}
