import maj_code


def nouveautes():
    """(nombre de nouveautés sur la branche distante, branche), sans rien récupérer d'autre que la liste (git fetch) ;
    (0, branche ou "") si git ne peut pas le dire."""
    code, branche = maj_code._git("rev-parse", "--abbrev-ref", "HEAD")
    if code:
        return 0, ""
    if maj_code._git("fetch", "--quiet")[0]:
        return 0, branche
    code, retard = maj_code._git("rev-list", "--count", "HEAD..@{u}")
    try:
        return (0 if code else int(retard or 0)), branche
    except ValueError:
        return 0, branche
