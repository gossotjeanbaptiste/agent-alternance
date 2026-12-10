import veille_tour


def a_proposer():
    """Faut-il demander en quittant « La tour est allumée : que faire ? » : réglage coché, tour utilisée ET allumée.
    Tour injoignable (en veille, éteinte), branche sans tour ou erreur : non, LMAgent quitte tout de suite."""
    if not veille_tour.active():
        return False
    try:
        import tour                      # absent de la branche local-simple
        return veille_tour.allumee(tour)
    except Exception:
        return False
