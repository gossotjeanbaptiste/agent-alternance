from tableau import doublons


def retenir(noms, o):
    """Ajoute l'entreprise o à {nom: villes} (pour ne pas la reprendre deux fois)."""
    noms.setdefault(doublons.norm(o["entreprise"]), set()).add(doublons.cle_lieu(o.get("lieu")))
