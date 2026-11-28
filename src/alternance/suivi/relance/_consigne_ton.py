def _consigne_ton(precedent, formel):
    if not precedent:
        return f"Ton : {'formel, « Madame, Monsieur, »' if formel else 'vouvoiement mais plus direct, en nommant la personne'}."
    return ("Voici le DERNIER MAIL que le candidat a envoyé à cette entreprise (c'est lui qu'on relance) :\n"
            f"<<<\n{precedent}\n>>>\n"
            "Avant d'écrire, observe ce mail : la formule d'appel utilisée (« Madame, Monsieur, », "
            "« Bonjour Monsieur X, », prénom…), le vouvoiement ou le tutoiement, le niveau de formalité, "
            "le poste visé et les arguments mis en avant.\n"
            "La relance doit garder EXACTEMENT le même ton et la même formule d'appel, rester cohérente avec "
            "ce mail (même poste, même interlocuteur), et y faire référence sans recopier ses paragraphes. "
            "Si ce mail était déjà une relance, ne répète pas les mêmes phrases.")
