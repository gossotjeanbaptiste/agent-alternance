import icone_tache


def quitter(code=0, par_l_utilisateur=False, choix=None):
    """Ferme LMAgent (serveur web compris) ; une routine lancée continue dans son propre processus.
    par_l_utilisateur : icône ou bouton ⏻ -> la tour est mise en veille ou éteinte si l'utilisateur le veut : choix
    donné par la page (bouton ⏻ : "veille", "eteindre" ou ""), sinon (None : icône) demandé par une fenêtre Windows.
    Jamais pour une fermeture automatique (mise à jour : LMAgent se relance tout de suite), d'où False par défaut."""
    icone_tache.arreter()
    if par_l_utilisateur:
        import time
        import veille_tour
        choix = veille_tour.demander() if choix is None else choix
        if choix:
            veille_tour.en_quittant(choix)
        veille_tour.ARRET["fini"] = True
        time.sleep(2)            # la page de fermeture lit la fin du journal avant que l'interface s'arrête
    icone_tache.os._exit(code)
