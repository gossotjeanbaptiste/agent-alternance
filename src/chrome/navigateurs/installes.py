from chrome import navigateurs


def installes():
    """[{"cle", "nom", "prerempli"}] : navigateurs trouvés (celui par défaut en premier), puis toujours le
    navigateur par défaut de Windows."""
    defaut = navigateurs.par_defaut()
    out = [{"cle": cle, "nom": nom_affiche + (" (navigateur par défaut)" if cle == defaut else ""),
            "prerempli": bati_chromium}
           for cle, (nom_affiche, _, bati_chromium) in navigateurs.NAVIGATEURS.items() if navigateurs.chemin(cle)]
    out.sort(key=lambda n: n["cle"] != defaut)
    return out + [{"cle": navigateurs.DEFAUT, "nom": "Navigateur par défaut de Windows", "prerempli": navigateurs.chromium(defaut)}]
