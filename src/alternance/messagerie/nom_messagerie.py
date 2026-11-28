import messagerie


def nom_messagerie():
    return "ta messagerie" if messagerie.type_messagerie() == "imap" else "Outlook"
