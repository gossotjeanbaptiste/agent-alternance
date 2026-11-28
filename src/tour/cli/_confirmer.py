def _confirmer(question, args):
    if "--oui" in args:
        return True
    return input(f"{question} [o/N] ").strip().lower() in ("o", "oui", "y")
