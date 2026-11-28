def _iso(jour):
    """« 13/11/2026 » -> « 2026-11-13 » (triable) ; "" si illisible."""
    j = str(jour or "").strip().split("/")
    return f"{j[2]}-{j[1].zfill(2)}-{j[0].zfill(2)}" if len(j) == 3 and all(x.isdigit() for x in j) else ""
