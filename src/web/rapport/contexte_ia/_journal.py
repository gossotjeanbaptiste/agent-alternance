def _journal(j):
    routines = ", ".join(f"{k} : {n}" for k, n in j["routines"].most_common()) or "aucune"
    reponses = ", ".join(f"{k} : {n}" for k, n in j["reponses"].most_common()) or "aucune"
    lignes = [f"Journaux lus : {j['jours']} jour(s)",
              f"Routines terminées : {sum(j['routines'].values())} ({routines}), {j['minutes']} min au total",
              f"Brouillons de candidature : {j['candidatures']} ; lettres prêtes pour un formulaire : {j['lettres']} ; "
              f"relances préparées : {j['relances_brouillon']}",
              f"Envois repérés dans la messagerie : {j['envois_vus']} ; relances envoyées repérées : {j['relances_vues']}",
              f"Réponses lues et classées par le modèle : {reponses}"]
    if j["problemes"]:
        lignes.append("Problèmes notés : " + " | ".join(j["problemes"][:6]))
    return lignes
