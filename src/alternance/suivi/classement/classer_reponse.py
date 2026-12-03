from suivi import classement


def classer_reponse(entreprise, sujet, corps):
    try:
        r = classement.llm_json(
            f"Un étudiant a candidaté pour une alternance chez « {entreprise} ». Voici une réponse reçue.\n"
            f"Sujet : {sujet}\n---\n{corps[:3000]}\n---\n"
            'Classe-la : {"type": "entretien" | "disponibilites" | "positive" | "refus" | "transmise" | "automatique" | "autre", '
            '"resume": "une phrase"}. ' + classement.SENS_TYPES)
        return r.get("type", "autre"), r.get("resume", "")
    except Exception as e:
        return "autre", f"(classement impossible : {e})"
