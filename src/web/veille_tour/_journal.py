import veille_tour


def _journal(message):
    veille_tour.ARRET["lignes"].append(message.strip())
    print(message)
    try:
        import agent
        agent.log(message)
    except Exception:
        pass
