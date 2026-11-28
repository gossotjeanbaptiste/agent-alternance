def _lettre_du_brouillon(entreprise):
    """Lettre du brouillon « adresse à trouver » de l'entreprise (sans la signature), ou ""."""
    import lettres
    import postuler
    from mails import adresse_a_trouver
    try:
        les_lettres, _ = lettres.lettres_et_signature()
    except Exception:
        return ""
    lettre = (les_lettres.get(adresse_a_trouver(entreprise))
              or lettres.lettre_sans_destinataire(entreprise, les_lettres.get(postuler.SANS_DESTINATAIRE) or []))
    return postuler.nettoyer(lettre) if lettre else ""
