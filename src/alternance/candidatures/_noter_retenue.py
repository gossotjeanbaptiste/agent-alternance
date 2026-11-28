import candidatures


def _noter_retenue(o, noms, domaines, sirets):
    """On retient l'entreprise pour ne pas la reprendre deux fois aujourd'hui (nom et ville, SIRET, domaine)."""
    candidatures.retenir(noms, o)
    if o.get("siret"):
        sirets.add(o["siret"])
    if o.get("email"):
        domaines.add(candidatures.domaine(o["email"]))
