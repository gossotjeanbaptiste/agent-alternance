import mise_a_jour


def annoncer():
    """Au lancement de l'interface puis toutes les INTERVALLE_H heures (fil en arrière-plan) : regarde s'il y a une
    nouvelle version, pour que les pages l'annoncent (installation ou téléchargement d'un clic), même quand
    l'installation automatique est coupée."""
    import threading
    import time

    def boucle():
        while True:
            try:
                mise_a_jour.rafraichir()
            except Exception as e:          # jamais d'arrêt de l'interface pour ça
                mise_a_jour.DISPONIBLE["erreur"] = str(e)
            time.sleep(mise_a_jour.INTERVALLE_H * 3600)
    threading.Thread(target=boucle, daemon=True).start()
