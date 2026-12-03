import re
import lettres


def _completer_candidature(l, brouillons, sig, deja):
    """Carte d'une candidature par mail (lettre du brouillon) ou par formulaire (lettre signée, réponses aux
    questions de La Bonne Alternance, ce que « Écrire ce qui manque » rédigerait)."""
    import reponses
    l["_mail"] = l.get("Statut") == "Brouillon"
    l["_lba"] = l.get("Statut") == "À postuler (La Bonne Alternance)"
    m = re.search(r"Formulaire : (\S+)", str(l.get("Notes") or ""))
    l["_formulaire"] = m.group(1) if m and l["_lba"] else ""  # 2e solution : le formulaire du site
    # réponses aux trois questions : formulaire La Bonne Alternance (offre ou candidature spontanée)
    l["_questions"] = reponses.questions_attendues(l.get("Statut"), l.get("Poste"))
    l["_reponses"] = reponses.en_liste(deja.get((l.get("Lien") or "").strip()) or {}) if l["_questions"] else []
    l["_site"], l["_recherche"] = lettres.site_ou_recherche(l)
    if l["_mail"]:  # brouillon de mail : la signature est déjà celle de la messagerie
        from mails import adresse_a_trouver, adresses   # brouillon adressé à l'une des adresses de la candidature,
        l["_lettre"] = next((brouillons[a] for a in adresses(l.get("Email")) if a in brouillons), None)
        if l["_lettre"] is None:   # sinon adresse trouvée après coup (import) : brouillon encore adressé à « à trouver »
            l["_a_trouver_adresse"] = adresse_a_trouver(l.get("Entreprise"))   # « Abandonner » : ce brouillon-là
            l["_lettre"] = brouillons.get(l["_a_trouver_adresse"])
            l["_destinataire_a_mettre"] = l["_lettre"] is not None
        return
    lettre = brouillons.get((l.get("Lien") or "").strip())
    l["_lettre"] = (lettre + "\n\n" + sig) if lettre and sig else lettre
    if (l.get("Lien") or "").strip():
        from redaction import manque
        l["_manque"] = manque(l.get("Statut"), (l.get("Lien") or "").strip(), bool(lettre), deja)
