def est_essai(bloc):
    return ("essai" in bloc[0] and bloc[0].startswith("=====")) or any(l.startswith("[essai]") for l in bloc)
