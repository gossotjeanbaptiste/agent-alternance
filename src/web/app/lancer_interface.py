import threading
import webbrowser
import app


def lancer_interface():
    """Démarre l'interface et ouvre le navigateur (ou ouvre celle qui tourne déjà)."""
    url = f"http://{app.HOTE}:{app.PORT}"
    if app.deja_lancee():
        print(f"L'interface tourne déjà : ouverture de {url} dans le navigateur.")
        webbrowser.open(url)
        return
    import emplacements
    import icone_tache
    print(f"Interface : {url}  (accessible uniquement depuis ce PC — bouton Quitter ou icône près de l'horloge)")
    icone_tache.demarrer(url, emplacements.RESSOURCES / "web" / "static" / "logo.png")
    import routines
    routines.surveiller_file()      # file d'attente : la routine suivante démarre à la fin de la précédente
    import lettres
    lettres.relire_en_fond()        # lettres des brouillons lues tout de suite : la page À postuler s'ouvre sans attendre
    import os
    if not os.environ.pop("LMAGENT_SANS_NAVIGATEUR", None):   # relancée après une mise à jour par git : page déjà ouverte
        threading.Timer(1.2, lambda: webbrowser.open(url)).start()
    try:
        app.creer_app().run(host=app.HOTE, port=app.PORT, debug=False, use_reloader=False)
    except KeyboardInterrupt:            # Ctrl+C dans le terminal : quitté par l'utilisateur
        icone_tache.arreter()
        import veille_tour
        choix = veille_tour.demander()
        if choix:
            veille_tour.en_quittant(choix)
    finally:
        icone_tache.arreter()
