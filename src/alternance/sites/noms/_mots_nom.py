from sites import noms


def _mots_nom(nom):
    """Mots du nom, initiales regroupées : « E.S.I. France » -> esi, france."""
    mots, sigle = [], ""
    for m in noms._norm(nom).split():
        if len(m) == 1:
            sigle += m
            continue
        if sigle:
            mots.append(sigle)
            sigle = ""
        mots.append(m)
    return mots + ([sigle] if sigle else [])
