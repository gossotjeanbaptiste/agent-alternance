from collections import Counter
from datetime import date
from datetime import timedelta
import statistiques


def calculer(lignes, aujourd_hui=None):
    aujourd_hui = aujourd_hui or date.today()
    envoyees = [l for l in lignes if l.get("Date envoi")]
    repondues = [l for l in envoyees if statistiques.a_repondu(l)]
    semaines = statistiques.par_semaine(envoyees, aujourd_hui)
    canaux = Counter(statistiques.canal(l.get("Statut")) for l in envoyees).most_common()
    dans_7_jours = aujourd_hui + timedelta(days=7)
    relances = [l for l in lignes if l.get("Statut") in {"Candidaté (mail)", "Relancé"}
                and l.get("Relance prévue") and l["Relance prévue"] <= dans_7_jours]
    return {
        "envoyees": len(envoyees),
        "cette_semaine": semaines[-1]["n"],
        "semaine_derniere": semaines[-2]["n"],
        "semaine": semaines[-1]["semaine"],
        "reponses": len(repondues),
        "taux": round(100 * len(repondues) / len(envoyees)) if envoyees else 0,
        "entretiens": sum(1 for l in lignes if l.get("Statut") in statistiques.ENTRETIENS),
        "en_cours": sum(1 for l in lignes if l.get("Statut") in statistiques.EN_ATTENTE),
        "a_postuler": sum(1 for l in lignes if l.get("Statut") in statistiques.PAGE_A_POSTULER),   # = cartes de « À postuler »
        "relances_7j": len(relances),
        "semaines": semaines,
        "maxi": max([w["n"] for w in semaines] + [1]),
        "moyenne": round(sum(w["n"] for w in semaines) / len(semaines), 1),
        "etapes": statistiques.etapes(lignes),
        "total": len(lignes),
        "canaux": canaux,
        "maxi_canal": max([n for _, n in canaux] + [1]),
    }
