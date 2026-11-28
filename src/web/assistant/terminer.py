import assistant


def terminer():
    assistant._ecrire_agent({"assistant_a_faire": False})
    return True, "Configuration terminée."
