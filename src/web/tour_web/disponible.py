import tour_web


def disponible():
    """La partie Tour s'affiche si le paquet src/tour est présent ET qu'un deuxième PC est utilisé (réglage utiliser_tour)."""
    import agent
    return tour_web.tour is not None and agent.utiliser_tour()
