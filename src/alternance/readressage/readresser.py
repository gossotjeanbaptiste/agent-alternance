import readressage


def readresser(ol, liste):
    """Réadresse dans la messagerie ol les brouillons des paires (entreprise, remplacement, adresse trouvée) : ceux
    qui sont encore adressés au remplacement, et seulement s'il n'y a pas déjà un brouillon vers l'adresse trouvée
    (pas de doublon). Renvoie (entreprises réadressées, [« entreprise : erreur »])."""
    if not liste or not hasattr(ol, "readresser_brouillons"):
        return [], []
    presents = {a.lower() for a in ol.destinataires_brouillons()}
    faites, erreurs = [], []
    for ent, ancienne, nouvelle in liste:
        if ancienne not in presents or any(a in presents for a in readressage.adresses(nouvelle)):
            continue
        try:
            if ol.readresser_brouillons(ancienne, nouvelle):
                faites.append(ent)
        except Exception as e:
            erreurs.append(f"{ent} : {e}")
    return faites, erreurs
