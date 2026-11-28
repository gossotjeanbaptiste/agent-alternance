import difflib
from suivi import ailleurs


def _ligne(suivi, lu, jour):
    """Ligne du tableau de cette candidature, ou None (entreprise absente, ou même entreprise pour un autre poste)."""
    n = ailleurs.norm(lu.entreprise)
    memes = [r for r in suivi.rows() if ailleurs._meme_nom(n, ailleurs.norm(suivi.get(r, "Entreprise")))] if len(n) >= 2 else []
    if not memes or not lu.poste:
        return memes[-1] if memes else None
    for r in reversed(memes):
        poste, statut = str(suivi.get(r, "Poste") or ""), suivi.get(r, "Statut") or ""
        envoi = ailleurs.as_date(suivi.get(r, "Date envoi"))
        if not poste or ailleurs._sans_accents(poste).startswith("candidature spontan") or statut in ailleurs.A_POSTULER \
                or statut.startswith("Brouillon") or (envoi and abs((jour - envoi).days) <= 2) \
                or difflib.SequenceMatcher(None, ailleurs.norm(poste), ailleurs.norm(lu.poste)).ratio() >= 0.6:
            return r
    return None
