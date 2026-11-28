from datetime import date
import argparse


def _arguments():
    """Options de la ligne de commande : --relances, --recherche, --essai, --depuis AAAA-MM-JJ."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--suivi", "--relances", action="store_true", dest="relances",
                    help="seulement suivi des réponses + relances")
    ap.add_argument("--recherche", action="store_true", help="seulement les nouvelles candidatures")
    ap.add_argument("--essai", action="store_true", help="ne rien écrire")
    ap.add_argument("--depuis", type=date.fromisoformat, default=None, metavar="AAAA-MM-JJ",
                    help="ne lire les mails envoyés et reçus qu'à partir de ce jour (plus rapide)")
    return ap.parse_args()
