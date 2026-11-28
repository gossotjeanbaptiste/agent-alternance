import agent
import sys
import time
from agent import conversation


# --- Points d'entrée -----------------------------------------------------------
def run_auto(consigne: str, nom: str):
    agent.AUTO = True
    agent.log(f"===== TÂCHE AUTO « {nom} » =====")
    agent.log(f"Consigne : {consigne}")
    agent.ensure_server()
    messages = [{"role": "system", "content": agent.system_prompt()},
                {"role": "user", "content": consigne}]
    t = time.time()
    try:
        agent.say(f"Compte rendu : {conversation.run_turn(messages)}")
    except Exception as e:
        agent.say(f"❌ Échec : {e}")
        sys.exit(1)
    agent.log(f"===== Fin ({time.time() - t:.0f} s) =====\n")
