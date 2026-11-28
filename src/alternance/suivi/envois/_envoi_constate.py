from suivi import envois


def _envoi_constate(p, l):
    s = p.suivi
    premier, dernier = l.mes_envois[0][0], l.mes_envois[-1][0]
    if l.statut == "Brouillon":
        s.set(l.row, "Statut", envois.MAIL)
        s.set(l.row, "Date envoi", premier.date())
        s.set(l.row, "Dernière action", premier.date())
        s.set(l.row, "Relance prévue", envois.date_relance(premier.date()))
        l.statut, l.derniere = envois.MAIL, premier.date()
        envois.say(f"   ✉️  {l.ent} : envoyé le {premier:%d/%m}")
        p.bilan["envoi(s) repéré(s)"] += 1
    elif l.statut in ("Relance en brouillon", "Relance programmée") and l.derniere and dernier.date() > l.derniere:
        nb = int(s.get(l.row, "Nb relances") or 0)
        s.set(l.row, "Statut", "Relancé")
        s.set(l.row, "Dernière action", dernier.date())
        s.set(l.row, "Relance prévue", envois.date_relance(dernier.date()) if nb < envois.CFG["relances_max"] else None)
        l.statut, l.derniere = "Relancé", dernier.date()
        envois.say(f"   🔁 {l.ent} : relance envoyée le {dernier:%d/%m}")
        p.bilan["relance(s) envoyée(s) repérée(s)"] += 1
