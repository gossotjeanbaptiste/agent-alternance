from datetime import date
import commun
from suivi import lecture


def mettre_a_jour(suivi, ol, relancer=True):
    """Lit la messagerie (envois, réponses, non-remises) et met le tableau à jour ; relancer=False : sans écrire
    les brouillons de relance dus (routine « Mails reçus »)."""
    lecture.say(f"📬 Lecture de {lecture.nom_messagerie()}...")
    commun.etape(f"Lecture de {lecture.nom_messagerie()}", "mails envoyés, reçus, brouillons")
    lecture.readresser_brouillons(suivi, ol, relancer)   # adresse trouvée après coup, avant la lecture
    p = lecture.Passage(suivi, ol)
    lignes = list(suivi.rows())
    for k, row in enumerate(lignes, 1):
        commun.etape("Suivi des réponses", suivi.get(row, "Entreprise"), k, len(lignes))
        lecture._passer_en_revue(p, row)
    commun.etape("Candidatures faites ailleurs", "accusés de réception et réponses")
    lecture.ailleurs.traiter(p)   # accusés de réception / réponses de candidatures faites hors de LM Agent
    lecture.say("📊 Bilan : " + (", ".join(f"{n} {quoi}" for quoi, n in p.bilan.items()) if p.bilan else
                         "rien de nouveau dans la messagerie depuis le dernier passage (les réponses déjà classées et "
                         "les accusés de réception automatiques ne changent pas le tableau)."))
    if not relancer:
        if p.a_relancer:
            lecture.say(f"   {len(p.a_relancer)} relance(s) due(s) : elles seront écrites par la routine « Relances »")
        return
    p.a_relancer.sort(key=lambda x: lecture.as_date(suivi.get(x[0], "Relance prévue")) or date.min)
    maxi = lecture.CFG.get("relances_max_par_jour", 5)
    if len(p.a_relancer) > maxi:
        lecture.say(f"   {len(p.a_relancer)} relances dues : {maxi} aujourd'hui, les autres les jours suivants")
    dues = p.a_relancer[:maxi]
    for k, (row, (t, sujet, item)) in enumerate(dues, 1):
        ent = suivi.get(row, "Entreprise")
        commun.etape("Rédaction des relances", ent, k, len(dues), ligne=f"   ⏳ Relance de {ent} ({k}/{len(dues)})…")
        lecture.preparer_relance(suivi, ol, row, t, sujet, item)
    lecture.etiqueter(ol)
