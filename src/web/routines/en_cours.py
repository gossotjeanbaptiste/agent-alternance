import routines


def en_cours():
    """Une routine tourne (lancée ici ou programmée) : le tableau ne doit pas être modifié depuis l'interface."""
    return routines.lancee_ici() or routines.externe() is not None
