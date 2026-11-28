import relations


def _cle(r):
    """Une relation : son profil (URL) s'il est connu, sinon son nom et son entreprise."""
    url = str(r.get("URL") or "").strip().rstrip("/").lower()
    return url or (relations.norm(f"{r.get('First Name', '')} {r.get('Last Name', '')}"), relations.norm(r.get("Company")))
