import sans_fenetre


def drapeaux(creationflags, console):
    """Drapeaux de création à utiliser : CREATE_NO_WINDOW ajouté sans console, sauf choix explicite de fenêtre."""
    if console or creationflags & (sans_fenetre.CREATE_NEW_CONSOLE | sans_fenetre.DETACHED_PROCESS):
        return creationflags
    return creationflags | sans_fenetre.CREATE_NO_WINDOW
