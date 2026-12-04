import reponses
import candidatures


def rediger_candidature(o):
    mail = o.get("email") or ""
    formel = candidatures.est_generique(mail) or not o.get("contact")
    r = candidatures.llm_json(
        f"{candidatures.PROFIL}\n\n---\nÉcris un mail de candidature pour cette entreprise :\n"
        f"- Entreprise : {o['entreprise']}\n- Poste / offre : {o.get('poste') or 'candidature spontanée'}\n"
        f"- Lieu : {o.get('lieu') or '?'}\n- Contact : {o.get('contact') or 'inconnu'}\n"
        f"- Ce qu'on sait de l'entreprise / de l'offre : {o.get('infos') or 'rien de plus'}\n"
        f"Ton : {'formel, « Madame, Monsieur, »' if formel else 'vouvoiement, plus direct, « Bonjour Madame/Monsieur Nom, »'}.\n"
        f"{reponses.NE_PAS_INVENTER}{reponses.PROJETS_SANS_NOM}{candidatures.interdits()}"
        '{"objet": "objet du mail", "corps": "corps du mail, paragraphes séparés par une ligne vide"}')
    return r["objet"], r["corps"]
