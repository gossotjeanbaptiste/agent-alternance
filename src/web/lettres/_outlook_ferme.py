def _outlook_ferme():
    """Vrai si la messagerie est l'Outlook classique et qu'il n'est pas lancé : la page ne l'ouvre pas
    (le lancer prend ~20 s, la page semblait ne pas répondre et il fallait cliquer deux fois)."""
    from messagerie import type_messagerie
    if type_messagerie() != "outlook":
        return False
    import outlook
    return not outlook._outlook_lance()
