import base64


def utf7_imap(texte):
    """Nom de dossier / libellé en UTF-7 modifié (RFC 3501) : « Adresse à trouver » -> « Adresse &AOA- trouver »."""
    res, tampon = [], []

    def vider():
        if tampon:
            b64 = base64.b64encode("".join(tampon).encode("utf-16-be")).decode().rstrip("=")
            res.append("&" + b64.replace("/", ",") + "-")
            tampon.clear()
    for c in texte:
        if 0x20 <= ord(c) <= 0x7E:
            vider()
            res.append("&-" if c == "&" else c)
        else:
            tampon.append(c)
    vider()
    return "".join(res)
