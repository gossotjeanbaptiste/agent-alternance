def cle(l):
    """Identifiant d'une entreprise de la liste : son SIRET, sinon son nom."""
    return l.get("SIRET") or l.get("Entreprise") or ""
