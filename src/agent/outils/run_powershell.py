import agent
import subprocess


def run_powershell(command: str) -> str:
    if agent.AUTO and not agent.CONFIG["powershell_en_auto"]:
        return "Interdit en mode automatique (powershell_en_auto = false dans config.json). Utilise les autres outils."
    if not agent._confirm(f"Exécuter :\n   {command}"):
        return "Refusé par l'utilisateur."
    r = subprocess.run(
        ["powershell", "-NoProfile", "-Command", command],
        cwd=agent.WORKSPACE, capture_output=True, text=True, timeout=300,
        encoding="utf-8", errors="replace",
    )
    out = (r.stdout + ("\n[stderr]\n" + r.stderr if r.stderr else "")).strip()
    return f"(code {r.returncode})\n{out[:10000] or '(aucune sortie)'}"
