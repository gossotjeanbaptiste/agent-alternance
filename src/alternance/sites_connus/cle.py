import sites_connus


def cle(o):
    """Clé d'une entreprise : son SIRET, sinon son nom et sa ville (« pixelo|lyon ») ; "" sans nom ni SIRET."""
    if o.get("siret"):
        return str(o["siret"])
    nom = sites_connus.norm(o.get("entreprise") or "")
    return f"{nom}|{sites_connus.cle_lieu(o.get('lieu'))}" if nom else ""
