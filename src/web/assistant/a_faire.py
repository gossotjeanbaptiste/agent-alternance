import emplacements
import assistant


def a_faire():
    """Vrai tant que l'assistant n'est pas terminé (installation neuve)."""
    c = assistant._lire(emplacements.config_agent())
    return c is None or bool(c.get("assistant_a_faire"))
