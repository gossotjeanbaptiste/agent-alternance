import veille_tour

REPONSES = {6: "veille", 7: "eteindre"}     # Oui / Non de MessageBoxW (Annuler = 2 : laisser allumée)
STYLE = 0x3 | 0x20 | 0x200 | 0x10000 | 0x40000   # Oui / Non / Annuler, « ? », Annuler par défaut, au premier plan


def demander():
    """Fermeture par l'icône près de l'horloge ou Ctrl+C, tour allumée : fenêtre Windows « La tour est allumée : que
    faire ? » (MessageBoxW n'a pas de boutons à soi : Oui = veille, Non = éteindre, Annuler = laisser allumée).
    Renvoie "veille", "eteindre" ou None (rien à demander, laissée allumée, fenêtre impossible)."""
    if not veille_tour.a_proposer():
        return None
    maj = f"⚠️ {veille_tour.MAJ_EN_ATTENTE}\n\n" if veille_tour.mise_a_jour_en_attente() else ""
    texte = ("La tour est allumée : que faire ?\n\n"
             "Oui : la mettre en veille\nNon : l'éteindre\nAnnuler : la laisser allumée\n\n"
             f"{maj}{veille_tour.AIDE_EXTINCTION}\n(LM Studio y est fermé avant ; rien n'est fait si quelqu'un se sert "
             "de sa carte graphique.)")
    try:
        import ctypes
        r = ctypes.windll.user32.MessageBoxW(None, texte, "Quitter LMAgent", STYLE)
    except (AttributeError, OSError):
        return None
    return REPONSES.get(r)
