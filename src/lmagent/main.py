import sys
import lmagent


def main(args=None):
    args = list(sys.argv[1:] if args is None else args)
    lmagent.preparer_sortie(args)
    import sans_fenetre
    sans_fenetre.activer()   # sans console : pas de terminal qui clignote à chaque commande lancée
    if "--routine" in args:
        return lmagent.routine(args)
    if "--postuler" in args:
        return lmagent.script("postuler", args, {"--reponses"})
    if "--maj-tableau" in args:
        return lmagent.script("maj_tableau", args, {"--voir"})
    if "--agent" in args:
        return lmagent.agent(args)
    return lmagent.interface()
