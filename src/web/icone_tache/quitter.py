import icone_tache


def quitter(code=0, par_l_utilisateur=False, veille=None):
    """Ferme LMAgent (serveur web compris) ; une routine lancée continue dans son propre processus.
    par_l_utilisateur : icône ou bouton ⏻ -> la tour est mise en veille si l'utilisateur le veut : veille donné par
    la page (bouton ⏻), sinon (None : icône) demandé par une fenêtre Windows. Jamais pour une fermeture automatique
    (mise à jour : LMAgent se relance tout de suite), d'où False par défaut."""
    icone_tache.arreter()
    if par_l_utilisateur:
        import time
        import veille_tour
        if veille_tour.demander() if veille is None else veille:
            veille_tour.en_quittant()
        veille_tour.ARRET["fini"] = True
        time.sleep(2)            # la page de fermeture lit la fin du journal avant que l'interface s'arrête
    icone_tache.os._exit(code)
