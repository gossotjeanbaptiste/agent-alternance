import agent
import json


def _executer(call):
    """Exécute un appel d'outil demandé par le modèle ; renvoie le résultat en texte (ou l'erreur)."""
    name = call["function"]["name"]
    try:
        args = json.loads(call["function"].get("arguments") or "{}")
        agent.say(f"🔧 {name}({', '.join(f'{k}={str(v)[:80]!r}' for k, v in args.items())})")
        return str(agent.TOOLS[name][0](**args))
    except Exception as e:
        return f"Erreur : {e}"
