import mails


def domaine(mail):
    return mail.split("@")[-1].lower() if mails.est_adresse(mail) else ""
