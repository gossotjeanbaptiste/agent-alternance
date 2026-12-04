import reglages
import reponses as reponses_paquet


def rediger_reponses(o):
    """{clé: texte} des réponses pour l'entreprise o (entreprise, poste, lieu, infos)."""
    from modele import llm_json
    consignes = "\n".join(f'- "{cle}" : {consigne}' for cle, _, consigne in reponses_paquet.QUESTIONS)
    r = llm_json(
        f"{reponses_paquet.PROFIL}\n\n---\nJe postule via un formulaire en ligne qui pose trois questions. "
        f"Rédige mes réponses, à la première personne, pour cette entreprise :\n"
        f"- Entreprise : {o['entreprise']}\n- Poste / offre : {o.get('poste') or 'candidature spontanée'}\n"
        f"- Lieu : {o.get('lieu') or '?'}\n- Ce qu'on sait de l'entreprise : {o.get('infos') or 'rien de plus'}\n\n"
        f"Questions :\n{consignes}\n\n"
        f"Chaque réponse : {reglages.valeur('redaction.longueur_reponses')}, ton sincère et professionnel, "
        "sans formule de politesse, sans inventer d'expérience absente du profil.\n"
        + reponses_paquet.NE_PAS_INVENTER + reponses_paquet.PROJETS_SANS_NOM + reponses_paquet.interdits() +
        "{" + ", ".join(f'"{cle}": "..."' for cle, _, _ in reponses_paquet.QUESTIONS) + "}")
    return {cle: str(r.get(cle) or "").strip() for cle, _, _ in reponses_paquet.QUESTIONS}
