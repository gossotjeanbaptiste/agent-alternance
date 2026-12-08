from imap import lecture


def _parties_texte(corps, prefixe=""):
    """[(section, sous-type, encodage, jeu de caractères)] des parties texte d'un BODYSTRUCTURE déjà lu par
    _structure (pièces jointes exclues), dans l'ordre du mail. Section IMAP : « 1 », « 1.1 », « 2.1.1 »…"""
    if not isinstance(corps, list) or not corps:
        return []
    if isinstance(corps[0], list):      # multipart : les sous-parties en tête, puis le sous-type (texte)
        res, n = [], 0
        while n < len(corps) and isinstance(corps[n], list):
            res += lecture._parties_texte(corps[n], f"{prefixe}{n + 1}.")
            n += 1
        return res
    if len(corps) < 6 or str(corps[0]).upper() != "TEXT":
        return []
    disposition = corps[9] if len(corps) > 9 else None
    if isinstance(disposition, list) and disposition and str(disposition[0]).upper() == "ATTACHMENT":
        return []
    params = corps[2] if isinstance(corps[2], list) else []
    jeu = next((str(params[i + 1]) for i in range(0, len(params) - 1, 2)
                if str(params[i]).upper() == "CHARSET"), "utf-8")
    return [(prefixe.rstrip(".") or "1", str(corps[1]).lower(), str(corps[5] or "7BIT").upper(), jeu)]
