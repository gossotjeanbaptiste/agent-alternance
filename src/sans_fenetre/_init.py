import sans_fenetre


def _init(self, *args, creationflags=0, **kwargs):
    sans_fenetre._ORIGINAL(self, *args, creationflags=sans_fenetre.drapeaux(creationflags, sans_fenetre.a_une_console()), **kwargs)
