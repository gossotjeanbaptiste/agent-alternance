from suivi import lecture


def _passer_en_revue(p, row):
    l = lecture.Ligne(p.suivi, row)
    if not (l.statut in lecture.STATUTS_ACTIFS or l.hors_mail or l.a_reclasser):
        return
    if not l.mails:
        if not l.hors_mail:
            return  # « linkedin », « labonnealternance »... : pas une adresse, pas de suivi mail
        l.mail = ""
    l.mes_envois = p.envois_vers(p.envois, l.mails)
    lecture.envois.constater(p, l)
    if l.statut == "Brouillon":
        return
    l.depuis = lecture.as_date(p.suivi.get(row, "Date envoi")) or p.aujourd_hui
    if lecture.reponses.adresse_invalide(p, l) or lecture.reponses.reponses_recues(p, l):
        return
    lecture._relance_due(p, l)
