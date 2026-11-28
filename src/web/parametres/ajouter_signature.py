import commun


def ajouter_signature():
    """(case cochée ?, fichier HTML de signature utilisé à la place de la signature construite, ou "")."""
    c = commun.CFG
    m = c.get("messagerie") or {}
    f = (m.get("imap") or {}).get("signature_html") if m.get("type", "outlook") == "imap" else c.get("signature_html")
    return bool(c.get("ajouter_signature", False)), (f if f and commun.P(f).is_file() else "")
