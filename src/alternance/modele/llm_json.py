import modele


def llm_json(prompt, system=None):
    consigne = prompt + "\n\nRéponds UNIQUEMENT avec du JSON valide, sans texte autour."
    erreur = None
    for _ in range(modele.ESSAIS_JSON):
        txt = modele.llm(consigne, *([system] if system else []))
        try:
            return modele.lire_json(txt)
        except ValueError as e:
            erreur = e
            consigne = (prompt + "\n\nTa réponse précédente n'était pas du JSON valide. Réponds UNIQUEMENT avec du "
                        "JSON valide : clés et textes entre guillemets droits \", pas de virgule avant } ou ], "
                        "rien avant ni après.")
    raise erreur
