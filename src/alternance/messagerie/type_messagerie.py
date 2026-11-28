import messagerie


def type_messagerie():
    return ((messagerie.CFG.get("messagerie") or {}).get("type") or "outlook").lower()
