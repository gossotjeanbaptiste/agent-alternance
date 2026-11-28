import maj_code


def lancer_relance():
    """Prépare la relance, qui part dès que l'interface s'est fermée."""
    from mise_a_jour import lancer_detache
    lancer_detache(maj_code.commande_relance())
