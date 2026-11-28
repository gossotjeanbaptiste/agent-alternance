import sources


def activite_acceptee(code, c):
    """Vrai si le code NAF est dans les activités informatiques acceptées (ou inconnu : on garde)."""
    if not code:
        return True
    return any(str(code).startswith(p) for p in c.get("naf_acceptes", sources.NAF_ACCEPTES))
