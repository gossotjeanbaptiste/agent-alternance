def _meme_nom(a, b):
    return bool(b) and (a == b or (min(len(a), len(b)) >= 5 and (a in b or b in a)))
