import re


def _lignes_markdown(texte):
    """Lignes du premier tableau Markdown du texte (« | a | b | ») : cases sans espaces autour ni mise en forme
    (« **x** », « `x` », lien « [texte](url) » -> le texte s'il est une adresse mail ou web, sinon l'url sans
    « mailto: »). Ligne de séparation
    « |---| » ignorée ; [] s'il n'y a pas de tableau."""
    lignes, dedans = [], False
    for brute in str(texte or "").splitlines():
        l = brute.strip()
        if not l.startswith("|"):
            if dedans:
                break                   # fin du premier tableau
            continue
        dedans = True
        cases = [c.strip() for c in l.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cases if c):
            continue                    # | --- | :---: |
        propres = []
        for c in cases:
            c = re.sub(r"\[([^\]]*)\]\(([^)]*)\)", lambda m: m.group(1) if re.match(r"\S+@|https?://", m.group(1))
                       else re.sub(r"^mailto:", "", m.group(2)), c)
            propres.append(re.sub(r"^(\*\*|__|`)(.*)\1$", r"\2", c).strip())
        lignes.append(propres)
    return lignes
