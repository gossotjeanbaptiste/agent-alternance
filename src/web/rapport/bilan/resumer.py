from collections import Counter
from rapport import bilan


def resumer(lignes, debut, fin):
    """Résumé du tableau entre debut et fin (dates incluses)."""
    envoyees = [l for l in lignes if bilan.dans(l.get("Date envoi"), debut, fin)]
    envoyees.sort(key=lambda l: l["Date envoi"], reverse=True)
    reponses = [l for l in lignes if l.get("Statut") in bilan.REPONDU
                and bilan.dans(l.get("Dernière action") or l.get("Date envoi"), debut, fin)]
    reponses.sort(key=lambda l: l.get("Dernière action") or l.get("Date envoi"), reverse=True)
    st_reponses = Counter(l.get("Statut") for l in reponses)
    from statistiques import a_repondu    # même définition que le tableau de bord
    repondues_parmi = sum(1 for l in envoyees if a_repondu(l))
    return {
        "ajoutees": sum(1 for l in lignes if bilan.dans(l.get("Date ajout"), debut, fin)),
        "envoyees": len(envoyees),
        "par_canal": Counter(bilan.canal(l.get("Statut")) for l in envoyees).most_common(),
        "par_source": Counter((l.get("Source") or "?").split(" (")[0] for l in envoyees).most_common(),
        "reponses": len(reponses),
        "par_reponse": st_reponses.most_common(),
        "entretiens": sum(n for s, n in st_reponses.items() if s in bilan.ENTRETIENS),
        "refus": st_reponses.get("Refus", 0),
        "taux": round(100 * repondues_parmi / len(envoyees)) if envoyees else 0,
        "liste_envoyees": envoyees,
        "liste_reponses": reponses,
        "relances": bilan.relances_a_venir(lignes),
        **bilan.tout_le_tableau(lignes),
    }
