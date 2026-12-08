import re


def _par_uid(rep):
    """{uid: contenu} d'une réponse à un FETCH qui demande UID et une seule partie par mail."""
    res = {}
    for bloc in rep or []:
        if isinstance(bloc, tuple):
            m = re.search(rb"UID (\d+)", bloc[0])
            if m:
                res[m.group(1).decode()] = bloc[1]
    return res
