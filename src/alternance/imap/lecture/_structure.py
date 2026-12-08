import re
from imap import lecture


def _structure(texte):
    """Première expression IMAP entre parenthèses de texte (un BODYSTRUCTURE) en listes imbriquées :
    chaînes gardées telles quelles, NIL -> None, nombres en texte. None si texte ne commence pas par « ( »."""
    texte = texte.lstrip()
    if not texte.startswith("("):
        return None
    pile = [[]]
    for m in lecture.JETONS.finditer(texte):
        jeton = m.group(0)
        if jeton == "(":
            pile.append([])
        elif jeton == ")":
            fini = pile.pop()
            if len(pile) == 1:          # expression de départ refermée
                return fini
            pile[-1].append(fini)
        elif m.group(1) is not None:
            pile[-1].append(re.sub(r"\\(.)", r"\1", m.group(1)))
        else:
            pile[-1].append(None if jeton.upper() == "NIL" else jeton)
    return None
