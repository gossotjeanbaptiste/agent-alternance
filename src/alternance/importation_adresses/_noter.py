import importation_adresses


def _noter(s, liste):
    """Note dans le tableau s (en mémoire) chaque adresse trouvée de liste qui passe les vérifications (bonne ligne,
    toujours « adresse à trouver », adresse valide). Renvoie (notées, dont envoyées, refus détaillés)."""
    from mails import verifier_adresses
    notees = envoyees = 0
    refus = []
    for t in liste:
        row, raison = importation_adresses._retrouver(s, t)
        email, invalides = verifier_adresses(t["email"]) if row else ("", [])
        if row and (invalides or not email):
            raison = f"adresse invalide ({', '.join(invalides) or t['email']})"
        if raison:
            refus.append(f"ligne {t['ligne'] or '?'} ({t['entreprise'] or 'sans nom'}) : {raison}")
            continue
        importation_adresses._appliquer(s, row, email, t)
        notees, envoyees = notees + 1, envoyees + t["envoye"]
    return notees, envoyees, refus
