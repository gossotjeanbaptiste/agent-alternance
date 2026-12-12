from rapport import contexte_ia


def contexte(r, ecole=False):
    """Le bloc de données (texte) donné au modèle. ecole : rapport pour l'école, sans le travail des routines
    automatiques (ni outils, ni machines, ni problèmes techniques)."""
    import rapport
    t, lignes = r["t"], r.get("lignes") or []
    blocs = [f"Période du rapport : du {contexte_ia._d(r['debut'])} au {contexte_ia._d(r['fin'])} (rapport fait le {contexte_ia._d(r['genere'])}).",
             "", "--- Profil de l'étudiant ---", contexte_ia._profil() or "(non renseigné)",
             "", "--- Bilan chiffré (tableau de suivi) ---", rapport.texte(r, details=False, routines=not ecole)] + contexte_ia._envoyees(t)
    if t["liste_reponses"]:
        blocs += ["", "--- Contenu des réponses reçues sur la période ---"]
        for l in t["liste_reponses"][:contexte_ia.MAX_LIGNES]:
            blocs.append(f"- {l.get('Entreprise') or '?'} ({l.get('Statut')}) : "
                         f"{str(l.get('Dernière réponse') or '(pas de résumé)')[:contexte_ia.MAX_REPONSE]}")
    attente = sorted((l for l in lignes if l.get("Statut") in contexte_ia.EN_ATTENTE and l.get("Date envoi")),
                     key=lambda l: l["Date envoi"])
    if attente:
        blocs += ["", f"--- Candidatures toujours sans réponse ({len(attente)}, les plus anciennes d'abord) ---"]
        blocs += [f"- {l.get('Entreprise')} : envoyée le {contexte_ia._d(l['Date envoi'])}, {l.get('Statut')}, "
                  f"{l.get('Nb relances') or 0} relance(s)" for l in attente[:contexte_ia.MAX_LIGNES]]
    if t["relances"]:
        blocs += ["", "--- Relances prévues dans les 14 prochains jours ---"]
        blocs += [f"- {contexte_ia._d(l['Relance prévue'])} : {l.get('Entreprise')}" for l in t["relances"][:contexte_ia.MAX_LIGNES]]
    a_postuler = [l for l in lignes if l.get("Statut") in contexte_ia.PAGE_A_POSTULER]
    if a_postuler:
        blocs += ["", f"--- Candidatures prêtes, à finaliser par l'étudiant ({len(a_postuler)}) ---"]
        blocs += [f"- {l.get('Entreprise')} : {l.get('Statut')}" for l in a_postuler[:contexte_ia.MAX_LIGNES]]
    if not ecole:
        blocs += ["", "--- Activité des routines automatiques (journaux) ---"] + contexte_ia._journal(r["j"])
        blocs.append(f"Nouvelles entreprises écartées par le filtre d'activité (hors informatique) : {r['ecartees']}")
    return "\n".join(blocs)
