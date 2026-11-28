import tour
from tour import cli


def main(args):
    if not args or args[0] in ("-h", "--help", "aide"):
        print(tour.__doc__)
        return
    cmd, delai = args[0], 0 if "--maintenant" in args else 60
    simples = {"etat": cli._etat, "reveiller": tour.reveiller, "serveur": tour.demarrer_serveur,
               "fermer-lmstudio": cli._fermer_lmstudio, "tailscale": cli._tailscale, "annuler": tour.annuler}
    a_confirmer = {"veille": ("Mettre la tour en veille ?", tour.veille),
                   "eteindre": ("Éteindre la tour ?", lambda: tour.eteindre(delai)),
                   "redemarrer": ("Redémarrer la tour ?", lambda: tour.redemarrer(delai))}
    if cmd in simples:
        simples[cmd]()
    elif cmd in a_confirmer:
        question, action = a_confirmer[cmd]
        if cli._confirmer(question, args):
            action()
    else:
        print(f"Commande inconnue : {cmd}\n{tour.__doc__}")
