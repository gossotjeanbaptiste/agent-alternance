import veille_tour

OUI = 6                     # réponse « Oui » de MessageBoxW
STYLE = 0x4 | 0x20 | 0x10000 | 0x40000      # Oui / Non, point d'interrogation, au premier plan, au-dessus des fenêtres


def demander():
    """Fermeture par l'icône près de l'horloge ou Ctrl+C : petite fenêtre Windows « Mettre aussi la tour en veille ? ».
    False sans rien demander si le réglage est coupé ou la tour pas utilisée, ou si la fenêtre ne peut pas s'ouvrir."""
    if not veille_tour.active():
        return False
    try:
        import ctypes
        r = ctypes.windll.user32.MessageBoxW(None, "Mettre aussi la tour en veille ?\n\n(LM Studio y est fermé s'il a "
                                             "été ouvert par LMAgent ; rien n'est fait si quelqu'un se sert de sa "
                                             "carte graphique.)", "Quitter LMAgent", STYLE)
    except (AttributeError, OSError):
        return False
    return r == OUI
