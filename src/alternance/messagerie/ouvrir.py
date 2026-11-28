import messagerie


def ouvrir():
    """Objet messagerie : envois(), recus(), destinataires_brouillons(), programmes(), brouillon()…"""
    if messagerie.type_messagerie() == "imap":
        from imap import Imap
        return Imap()
    from outlook import Outlook
    return Outlook()
