class Injoignable(SystemExit):
    """Serveur IMAP injoignable (pas d'Internet, coupure) : passager, une routine attend qu'il revienne
    (messagerie.MessagerieSurveillee) ; reste un SystemExit : ailleurs, arrêt avec le message comme avant."""
    passager = True
