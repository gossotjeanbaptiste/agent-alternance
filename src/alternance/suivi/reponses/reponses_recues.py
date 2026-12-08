import re
from suivi import reponses


def reponses_recues(p, l):
    """Classe les nouvelles réponses et met le statut à jour. Vrai si une vraie réponse est arrivée (fin du suivi)."""
    s = p.suivi
    reps = reponses._rattachees(p, l)
    traitees = "" if l.a_reclasser else str(s.get(l.row, "Dernière réponse") or "")
    # seulement les mails plus récents que la dernière réponse traitée (« Dernière réponse » commence
    # par sa date) : sinon, après une 2e réponse, la 1re serait reclassée à chaque passage
    derniere_traitee = traitees[:16] if re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", traitees) else ""
    reps = [m for m in reps if f"{m['date']:%Y-%m-%d %H:%M}" > derniere_traitee]
    repondu = False
    for m in sorted(reps, key=lambda x: x["date"]):
        typ, resume = reponses.classement.classer_reponse(l.ent, m["sujet"], m["corps"])
        s.set(l.row, "Dernière réponse", f"{m['date']:%Y-%m-%d %H:%M} [{typ}] {resume}")
        if typ != "automatique":
            s.set(l.row, "Statut", reponses.STATUT_DU_TYPE.get(typ, "Réponse à lire"))
            s.set(l.row, "Relance prévue", None)
            reponses.noter_adresse(s, l, m["de"])
            repondu = True
        reponses.say(f"   📩 {l.ent} : réponse [{typ}] {resume}")
        p.bilan["accusé(s) de réception automatique(s)" if typ == "automatique" else "réponse(s) classée(s)"] += 1
    return repondu
