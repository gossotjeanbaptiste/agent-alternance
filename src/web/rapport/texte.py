import rapport


def texte(r, details=True, routines=True):
    """Le rapport en texte simple (sans couleur ni tableau), à coller où on veut. details : liste des candidatures
    et des réponses (données au modèle ; pas dans le bilan copié de la page) ; routines : travail des routines."""
    t, j = r["t"], r["j"]
    lignes = [f"Bilan de ma recherche d'alternance du {r['debut']:%d/%m/%Y} au {r['fin']:%d/%m/%Y}", "",
              f"- Candidatures envoyées : {t['envoyees']} ({rapport._liste(t['par_canal'])})",
              f"- Réponses reçues : {t['reponses']} ({rapport._liste(t['par_reponse'])})",
              f"- Entretiens ou réponses positives : {t['entretiens']}",
              f"- Taux de réponse des candidatures de la période : {t['taux']} %",
              f"- Entreprises ajoutées au suivi : {t['ajoutees']}",
              f"- Relances : {j['relances_brouillon']} préparée(s), {j['relances_vues']} envoyée(s) repérée(s)"]
    if routines:
        lignes += [f"- Entreprises écartées (hors informatique) : {r['ecartees']}",
                   f"- Routines automatiques terminées : {sum(j['routines'].values())}"]
    lignes += ["",
              f"Tout le tableau (pas seulement la période) : {t['total']} entreprises suivies, {t['en_attente']} candidatures en attente de réponse, "
              f"{t['a_postuler']} à postuler, {t['total_entretiens']} entretien(s) ou réponse(s) positive(s)."]
    if details and t["liste_envoyees"]:
        lignes += ["", "Candidatures envoyées :"]
        for l in t["liste_envoyees"]:
            poste = f" — {l['Poste']}" if l.get("Poste") else ""
            lieu = f" ({l['Lieu']})" if l.get("Lieu") else ""
            lignes.append(f"  {l['Date envoi']:%d/%m} {l.get('Entreprise') or '?'}{poste}{lieu} : {l.get('Statut') or ''}")
    if details and t["liste_reponses"]:
        lignes += ["", "Réponses :"]
        for l in t["liste_reponses"]:
            lignes.append(f"  {l.get('Entreprise') or '?'} : {l.get('Statut')}")
    return "\n".join(lignes)
