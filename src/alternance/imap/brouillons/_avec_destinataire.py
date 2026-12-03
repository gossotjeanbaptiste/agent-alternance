import re
from email.utils import make_msgid


def _avec_destinataire(brut, a):
    """Le mail brut (octets) avec « To: a » à la place de son destinataire et un nouveau « Message-ID » (la copie
    ne doit pas passer pour le même mail que l'original, mis ensuite à la corbeille) ; le reste (en-têtes, lettre,
    pièces jointes) est gardé octet pour octet. Un en-tête absent est mis en tête."""
    fin = re.search(rb"\r?\n\r?\n", brut)
    entetes, corps = (brut[:fin.start()], brut[fin.start():]) if fin else (brut, b"")
    nl = b"\r\n" if b"\r\n" in (entetes or b"\r\n") else b"\n"
    for nom, valeur in ((b"To", a.encode("ascii", "replace")), (b"Message-ID", make_msgid().encode())):
        ligne = nom + b": " + valeur
        motif = rb"(?im)^" + nom + rb":[^\r\n]*(?:\r?\n[ \t][^\r\n]*)*"   # avec ses lignes de suite (repliées)
        if re.search(motif, entetes):
            entetes = re.sub(motif, lambda m: ligne, entetes, count=1)
        else:
            entetes = ligne + nl + entetes
    return entetes + corps
