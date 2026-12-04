import routines


def surveiller_file():
    """Démarre (une fois, au lancement de l'interface) le fil qui lance la routine suivante de la file d'attente dès
    que la précédente est finie, et annonce chaque fin par une notification Windows. Une erreur de lancement est notée dans la console, sans arrêter la surveillance."""
    def boucle():
        while True:
            try:
                routines.annoncer_fin()        # avant la suivante : la fin de celle-ci est vue d'abord
                routines.lancer_suivante()
            except Exception as e:          # (ex. fichier du journal impossible à créer) : on réessaiera
                print(f"⚠️ File d'attente des routines : {e}")
            routines.threading.Event().wait(routines.PAUSE_FILE_S)
    routines.threading.Thread(target=boucle, daemon=True, name="file-routines").start()
