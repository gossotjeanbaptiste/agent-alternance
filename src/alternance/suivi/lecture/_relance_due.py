from datetime import datetime
import commun
from suivi import lecture


def _relance_due(p, l):
    """Relance due (mise dans la file), ou « Sans réponse » après la dernière relance."""
    s = p.suivi
    nb = int(s.get(l.row, "Nb relances") or 0)
    prevue = lecture.as_date(s.get(l.row, "Relance prévue"))
    if l.statut in (lecture.MAIL, "Relancé") and nb < lecture.CFG["relances_max"] and prevue \
            and prevue <= lecture.prochain_ouvrable(p.aujourd_hui, inclus=False):
        if not l.mes_envois and commun.DEPUIS:   # mail d'origine envoyé avant la date choisie
            l.mes_envois = p.envois_vers(p.envois_complets(), l.mails)
        if l.mes_envois:
            p.a_relancer.append((l.row, l.mes_envois[-1]))
        else:  # mail d'origine pas dans « Éléments envoyés » (autre boîte, webmail...) : relance sans transfert
            d = lecture.as_date(s.get(l.row, "Date envoi")) or p.aujourd_hui
            p.a_relancer.append((l.row, (datetime(d.year, d.month, d.day), "", None)))
    elif l.statut == "Relancé" and nb >= lecture.CFG["relances_max"] and l.derniere \
            and lecture.date_relance(l.derniere) <= p.aujourd_hui:
        s.set(l.row, "Statut", "Sans réponse")
        lecture.say(f"   💤 {l.ent} : sans réponse après {nb} relance(s)")
        p.bilan["passée(s) en « Sans réponse »"] += 1
