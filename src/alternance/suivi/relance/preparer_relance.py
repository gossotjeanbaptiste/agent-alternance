from datetime import date
import commun
import re
from suivi import relance


def preparer_relance(suivi, ol, row, t_envoi, sujet, item):
    ent = suivi.get(row, "Entreprise")
    mails = relance.adresses(suivi.get(row, "Email"))     # relance adressée à toutes les adresses de la candidature
    mail = mails[0] if mails else str(suivi.get(row, "Email") or "").strip()
    contact = suivi.get(row, "Contact") or ""
    nb = int(suivi.get(row, "Nb relances") or 0) + 1
    prevue = relance.as_date(suivi.get(row, "Relance prévue")) or date.today()
    jour = prevue if prevue > date.today() else relance.prochain_ouvrable(date.today(), inclus=False)
    quand = relance.heure_aleatoire(jour)
    formel = relance.est_generique(mail) or not contact
    try:
        corps = relance._rediger(ent, contact, nb, t_envoi, relance._consigne_ton(relance.texte_mail(item), formel), item is not None)
    except Exception as e:
        relance.say(f"   ⚠️ relance {ent} : échec de rédaction ({e})")
        return
    nom = (relance.CFG.get("signature_formulaire") or {}).get("nom") or ""
    sujet = sujet or ("Candidature en alternance - " + nom).rstrip(" -")
    sujet_relance = "Relance : " + re.sub(r"^(TR|Fwd?|RE|Relance)\s*:\s*", "", sujet, flags=re.I)
    if item is None:
        relance.say(f"   ℹ️ {ent} : mail d'origine introuvable dans Éléments envoyés, relance en nouveau mail")
    # Pas d'envoi différé posé par le script : il ne partirait que si l'Outlook classique est ouvert.
    # Tu planifies toi-même dans le nouvel Outlook (Envoyer -> Planifier l'envoi) : c'est le serveur qui envoie.
    ol.brouillon(relance.joindre(mails) or mail, sujet_relance, relance.texte_vers_html(corps), base=item,
                 pieces=commun.pieces_jointes() if item is None else ())
    relance._noter_relance(suivi, row, ent, nb, quand)
