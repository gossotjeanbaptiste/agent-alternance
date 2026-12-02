from suivi import reponses


def adresse_invalide(p, l):
    """Avis de non-remise vers les adresses depuis l'envoi : statut « Adresse invalide » si TOUTES les adresses de la
    candidature sont revenues (vrai dans ce cas) ; si une partie seulement, l'adresse refusée est notée dans Notes
    (une fois) et le suivi continue avec les autres.
    (Candidature faite autrement qu'en mail : un avis vers son adresse ne la concerne pas.)"""
    mails = l.mails or ([l.mail] if l.mail else [])
    if not mails or l.hors_mail:
        return False
    avis = [(m["corps"] + m["sujet"]).lower() for m in p.ndr if m["date"].date() >= l.depuis]
    refusees = [a for a in mails if any(a in t for t in avis)]
    if not refusees:
        return False
    s = p.suivi
    notes = str(s.get(l.row, "Notes") or "")
    if len(refusees) < len(mails):
        nouvelles = [a for a in refusees if f"Adresse refusée : {a}" not in notes]
        if nouvelles:
            s.set(l.row, "Notes", (" ".join(f"Adresse refusée : {a}." for a in nouvelles) + " " + notes).strip())
            reponses.say(f"   ⚠️ {l.ent} : adresse {', '.join(nouvelles)} refusée (avis de non-remise) ; "
                f"suivi poursuivi avec {', '.join(a for a in mails if a not in refusees)}")
        return False
    s.set(l.row, "Statut", "Adresse invalide")
    s.set(l.row, "Relance prévue", None)
    s.set(l.row, "Notes", f"Avis de non-remise reçu. {notes}".strip())
    reponses.say(f"   ❌ {l.ent} : adresse {', '.join(mails)} invalide")
    p.bilan["adresse(s) invalide(s)"] += 1
    return True
