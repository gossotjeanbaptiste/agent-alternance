import agent


def type_gpu():
    """'nvidia', 'amd', 'intel' ou 'cpu' — la carte dédiée passe avant la carte intégrée."""
    noms = " | ".join(agent.cartes_graphiques()).lower()
    if "nvidia" in noms:
        return "nvidia"
    if "radeon" in noms or "amd" in noms:
        return "amd"
    if "intel" in noms and ("arc" in noms or "iris" in noms or "uhd" in noms):
        return "intel"
    return "cpu"
