import agent


def _confirm(msg: str) -> bool:
    if agent.AUTO:
        return True
    return input(f"\n⚠️  {msg}\n   Autoriser ? [o/N] ").strip().lower() in ("o", "oui", "y", "yes")
