from datetime import timedelta
import statistiques


def par_semaine(envoyees, aujourd_hui, n=statistiques.SEMAINES):
    lundi = aujourd_hui - timedelta(days=aujourd_hui.weekday())
    res = []
    for i in range(n - 1, -1, -1):
        debut = lundi - timedelta(weeks=i)
        nb = sum(1 for l in envoyees if debut <= l["Date envoi"] < debut + timedelta(days=7))
        semaine, annee = statistiques.libelle_semaine(debut)
        res.append({"semaine": semaine, "annee": annee, "n": nb, "du": debut, "au": debut + timedelta(days=6)})
    return res
