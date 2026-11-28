import agent
import urllib.error
from agent import conversation


def run_chat():
    agent.ensure_server()
    print(f"🤖 Agent prêt ({agent.CONFIG['modele']})")
    print(f"   Accès : {', '.join(map(str, agent.ALLOWED))}")
    print("   /reset pour effacer la mémoire, /quit pour quitter\n")
    messages = [{"role": "system", "content": agent.system_prompt()}]
    while True:
        try:
            user = input("\033[1mToi > \033[0m").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not user:
            continue
        if user == "/quit":
            break
        if user == "/reset":
            messages = messages[:1]
            print("Mémoire effacée.\n")
            continue
        agent.log(f"Toi > {user}")
        messages.append({"role": "user", "content": user})
        try:
            reply = conversation.run_turn(messages)
            agent.log(f"Agent > {reply}")
            print(f"\n\033[32mAgent >\033[0m {reply}\n")
        except urllib.error.URLError as e:
            print(f"❌ Erreur de connexion : {e}\n")
