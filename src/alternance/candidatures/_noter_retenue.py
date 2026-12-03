import candidatures


def _noter_retenue(o, noms, domaines, sirets):
    """On retient l'entreprise pour ne pas la reprendre deux fois aujourd'hui (nom et ville, SIRET, domaine)."""
    candidatures.retenir(noms, o)
    if o.get("siret"):
        sirets.add(o["siret"])
    for a in candidatures.adresses(o.get("email")):   # adresse exacte pour une messagerie grand public
        d = candidatures.domaine(a)
        domaines.add(a if d in candidatures.DOMAINES_PERSO else d)
