from imap import texte


def _date_imap(d):
    return f"{d.day:02d}-{texte.MOIS[d.month - 1]}-{d.year}"
