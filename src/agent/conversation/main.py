import agent
import argparse
import sys
from agent import conversation


def main():
    ap = argparse.ArgumentParser(description="Agent IA local (LM Studio)")
    ap.add_argument("--task", help="consigne à exécuter automatiquement")
    ap.add_argument("--tache", help="nom d'un fichier taches/<nom>.txt à exécuter automatiquement")
    a = ap.parse_args()
    if a.tache:
        f = agent.TACHES / f"{a.tache}.txt"
        if not f.exists():
            agent.log(f"❌ Tâche introuvable : {f}")
            sys.exit(f"Tâche introuvable : {f}")
        conversation.run_auto(f.read_text(encoding="utf-8").strip(), a.tache)
    elif a.task:
        conversation.run_auto(a.task, "ligne de commande")
    else:
        conversation.run_chat()
