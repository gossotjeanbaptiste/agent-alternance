from suivi import ailleurs


def _mettre_a_jour(p, row, m, lu):
    s = p.suivi
    ent, statut, jour = s.get(row, "Entreprise"), s.get(row, "Statut") or "", m["date"].date()
    # mail déjà connu de cette ligne (« Dernière réponse » plus récente ou égale) : rien de nouveau
    if statut in ailleurs.FINAUX or f"{m['date']:%Y-%m-%d %H:%M}" <= ailleurs._date_traitee(str(s.get(row, "Dernière réponse") or "")):
        return
    if lu.type == "echec":
        if statut not in (ailleurs.LBA, ailleurs.C_LBA):
            return
        s.set(row, "Statut", "Adresse invalide")
        s.set(row, "Notes", f"{lu.resume}. {s.get(row, 'Notes') or ''}".strip())
        ailleurs.say(f"   ❌ {ent} : {lu.resume}")
        p.bilan["adresse(s) invalide(s)"] += 1
    elif lu.type == "automatique":
        if statut in ailleurs.A_POSTULER or statut.startswith("Brouillon") or not statut:
            s.set(row, "Statut", ailleurs._canal(lu, statut))
            s.set(row, "Date envoi", jour)
            s.set(row, "Dernière action", jour)
            s.set(row, "Relance prévue", None)
            ailleurs.say(f"   ✅ {ent} : candidature ({lu.plateforme}) confirmée le {jour:%d/%m}")
            p.bilan["candidature(s) faite(s) ailleurs confirmée(s)"] += 1
        else:
            p.bilan["accusé(s) de réception automatique(s)"] += 1
    else:
        s.set(row, "Statut", ailleurs.STATUT_DU_TYPE.get(lu.type, "Réponse à lire"))
        s.set(row, "Relance prévue", None)
        ailleurs.say(f"   📩 {ent} : réponse [{lu.type}] {lu.resume} (via {lu.plateforme})")
        p.bilan["réponse(s) classée(s)"] += 1
    s.set(row, "Dernière réponse", ailleurs._derniere_reponse(m, lu))
