import email.header


def _decoder(valeur):
    try:
        return str(email.header.make_header(email.header.decode_header(valeur or "")))
    except Exception:
        return valeur or ""
