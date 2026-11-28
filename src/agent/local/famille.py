import agent


def famille(niveau):
    """Famille de moteurs LM Studio du niveau : cuda (NVIDIA), vulkan (AMD, Intel), cpu."""
    if niveau == "carte_dediee":
        return "cuda" if "nvidia" in agent.carte_dediee().lower() else "vulkan"
    return "vulkan" if niveau == "carte_integree" else "cpu"
