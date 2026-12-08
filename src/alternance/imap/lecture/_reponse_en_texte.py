import re


def _reponse_en_texte(rep):
    """Réponse brute d'imaplib à un FETCH (morceaux, et tuples (début, littéral) quand le serveur envoie une
    valeur en « {n} » : nom de pièce jointe accentué…) remise en un seul texte, littéraux entre guillemets."""
    morceaux = []
    for bloc in rep or []:
        if isinstance(bloc, tuple):
            debut = bloc[0].decode(errors="replace")
            litteral = bloc[1].decode(errors="replace").replace("\\", "\\\\").replace('"', '\\"')
            morceaux.append(re.sub(r"\{\d+\}$", "", debut) + f'"{litteral}"')
        elif isinstance(bloc, bytes):
            morceaux.append(bloc.decode(errors="replace"))
    return " ".join(morceaux)
