import lettres
import refus
import ecartees


def lire():
    """{"a_examiner": [...], "demandees": [...], "abandonnees": [...]} : lignes du fichier, avec _cle, _raison,
    _site et _recherche (recherche Google sur le nom et la ville). Les candidatures faites n'apparaissent plus."""
    ecartees.noter_candidatures_faites()
    groupes = {"a_examiner": [], "demandees": [], "abandonnees": []}
    for l in refus.lire().values():
        if (l.get("Décision") or "").startswith(refus.FAITE):
            continue
        site, recherche = lettres.site_ou_recherche({"Entreprise": l["Entreprise"], "Lieu": l["Adresse"]})
        l = {**l, "_cle": refus.cle(l), "_raison": refus.raison(l), "_site": ecartees._site(l.get("Site")) or site,
             "_recherche": recherche, "_ville": ecartees.cle_lieu(l["Adresse"]),        # pour le tri
             "_villenom": ecartees.ville(l["Adresse"]),                                 # pour le filtre par ville
             "_premiere": ecartees._iso(l.get("Première fois")), "_derniere": ecartees._iso(l.get("Dernière fois"))}
        decision = l.get("Décision") or ""
        if decision == refus.ABANDONNEE:
            groupes["abandonnees"].append(l)
        elif decision.startswith(refus.DEMANDEE):
            groupes["demandees"].append(l)
        else:
            groupes["a_examiner"].append(l)
    for g in groupes.values():
        g.sort(key=lambda l: (l["Entreprise"] or "").lower())
    return groupes
