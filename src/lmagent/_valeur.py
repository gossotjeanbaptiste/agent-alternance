def _valeur(args, option, defaut=None):
    if option in args:
        i = args.index(option)
        if i + 1 < len(args):
            return args[i + 1]
    return defaut
