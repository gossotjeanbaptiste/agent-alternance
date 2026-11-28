import emplacements
import assistant


def config_agent():
    """config.json actuel, ou une config neuve (ce PC seulement) tirée du modèle d'exemple."""
    c = assistant._lire(emplacements.config_agent())
    if c is not None:
        return c
    c = assistant._lire(emplacements.RESSOURCES / "config.example.json") or {}
    c.update(utiliser_tour=False, serveurs=[{"nom": "ce PC", "url": "local"}], assistant_a_faire=True)
    return c
