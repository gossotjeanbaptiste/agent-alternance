import modele
from suivi import ailleurs_lecture


def lire_avec_le_modele(m):
    """Mail d'un logiciel de recrutement ou d'une entreprise : le modèle dit s'il s'agit d'une candidature
    de l'étudiant, de quelle entreprise, quel poste et ce qu'il annonce. None si ce n'en est pas une."""
    try:
        reponse = modele.llm_json(
            "Voici un mail reçu par un étudiant qui cherche une alternance.\n"
            f"Expéditeur : {m['de']}\nSujet : {m['sujet']}\n---\n{ailleurs_lecture._texte(m['corps'])[:3000]}\n---\n"
            "Ce mail parle-t-il d'une candidature que l'étudiant a envoyée (accusé de réception, réponse, refus, "
            "entretien…) ? Réponds en JSON : "
            '{"candidature": true | false, "entreprise": "entreprise ou cabinet qui recrute (pas le logiciel ni le '
            'site d\'emploi)", "poste": "intitulé du poste, vide si inconnu", '
            '"type": "automatique" | "entretien" | "disponibilites" | "positive" | "refus" | "transmise" | "autre", '
            '"resume": "une phrase"}. "automatique" = accusé de réception sans décision ; "transmise" = '
            "candidature transmise à un autre service ou aux RH, sans décision ; "
            '"disponibilites" = on demande ses disponibilités ou de convenir d\'un créneau (appel, entretien) '
            'sans date fixée ; "entretien" = entretien avec une date fixée. Ne devine pas l\'entreprise : '
            "vide si le mail ne la nomme pas.")
    except Exception as e:
        raise ailleurs_lecture.ModeleInjoignable(str(e)) from e
    if not reponse.get("candidature") or not str(reponse.get("entreprise") or "").strip():
        return None
    typ = reponse.get("type") if reponse.get("type") in ("automatique", "entretien", "disponibilites", "positive", "refus", "transmise") else "autre"
    return ailleurs_lecture.Lu(ailleurs_lecture._propre(reponse["entreprise"]), typ, "Site de l'entreprise", str(reponse.get("poste") or "").strip(),
              resume=str(reponse.get("resume") or ""))
