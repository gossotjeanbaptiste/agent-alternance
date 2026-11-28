def _cle(m):
    return f"{m['date']:%Y-%m-%d %H:%M}|{m['de'].lower()}|{m['sujet'].strip()}"
