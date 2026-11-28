import mails


def est_generique(mail):
    return (mail or "").split("@")[0].lower().split(".")[0] in mails.GENERIQUES
