import re
import planification


def taches():
    """[{"id", "routine", "heure", "fois", "prochaine", "etat"}] des routines planifiées, par routine puis heure."""
    r = planification._schtasks("/Query", "/FO", "CSV", "/NH")
    noms = []
    for l in planification._lignes(r.stdout if r.returncode == 0 else ""):
        nom = l[0].lstrip("\\")
        if planification.NOM_TACHE.match(nom) and nom not in noms:
            noms.append(nom)
    res = []
    for nom in noms:
        v = planification._schtasks("/Query", "/TN", nom, "/V", "/FO", "CSV", "/NH")
        l = next(iter(planification._lignes(v.stdout)), []) if v.returncode == 0 else []
        if len(l) < 9:          # colonnes de /V : hôte, nom, prochaine exécution, état, …, tâche à exécuter (9e)
            continue
        routine, hhmm = planification.NOM_TACHE.match(nom).groups()
        if hhmm:
            heure = f"{hhmm[:2]}:{hhmm[2:]}"
        else:                   # tâche d'une version précédente : l'heure de sa prochaine exécution
            h = re.search(r"\b(\d{1,2}:\d{2})", l[2])
            heure = h.group(1).zfill(5) if h else ""
        fois = re.search(r"--fois\s+(\d+)", l[8])
        res.append({"id": nom, "routine": routine, "heure": heure, "fois": int(fois.group(1)) if fois else 1,
                    "prochaine": l[2], "etat": l[3]})
    return sorted(res, key=lambda t: (planification.ROUTINES.index(t["routine"]), t["heure"]))
