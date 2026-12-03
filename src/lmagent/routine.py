import sys
import lmagent


def routine(args):
    nom = lmagent._valeur(args, "--routine")
    if nom not in lmagent.ROUTINES:
        sys.exit(f"Routine inconnue : {nom} (choisir parmi {', '.join(lmagent.ROUTINES)})")
    essai = ["--essai"] if "--essai" in args else []
    if lmagent._valeur(args, "--depuis"):   # mails envoyés et reçus lus à partir de ce jour (AAAA-MM-JJ)
        essai += ["--depuis", lmagent._valeur(args, "--depuis")]
    try:
        fois = max(1, int(lmagent._valeur(args, "--fois", 1)))
    except ValueError:
        fois = 1
    import avancement   # avancement en direct (page Routines), routine programmée comprise
    import os
    if not os.environ.get("LMAGENT_BOUCLE"):   # passage d'une boucle : la boucle tient déjà le verrou
        avancement.attendre_son_tour(nom)
    avancement.commencer(nom, fois, essai="--essai" in args)
    code = 1
    try:
        code = lmagent._routine(nom, fois, essai)
    finally:
        avancement.finir(code)
    return code
