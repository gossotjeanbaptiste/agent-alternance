from rapport import ia


def liste(n=20):
    """Rapports enregistrés (decrire), du plus récent au plus ancien."""
    tout = [d for f in ia.dossier().glob("rapport_*.md") if (d := ia.decrire(f.name))]
    return sorted(tout, key=lambda d: d["quand"], reverse=True)[:n]
