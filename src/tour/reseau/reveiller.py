import tour
from tour import reseau


def reveiller(attendre=True, log=reseau._print):
    """Rend le modèle de la tour joignable, en réparant ce qui est éteint :
    Tailscale de ce PC, tour en veille (Wake-on-LAN), Tailscale de la tour, serveur LM Studio.
    Renvoie True SEULEMENT si la tour dormait vraiment et que c'est nous qui l'avons
    réveillée (sinon on ne la rendormira jamais)."""
    tour.tailscale_local(log)
    if tour.lmstudio_ok():
        log("   La tour est allumée et son serveur LM Studio répond.")
        return False
    reveillee = False
    if not tour.ssh_ok() and not tour.ssh_lan_ok():
        log("   ⏰ Réveil de la tour (Wake-on-LAN)...")
        tour.wake_on_lan()
        if not attendre:
            return True
        if not reseau._attendre_reveil(log):
            return False  # pas de preuve qu'on l'a réveillée : on ne la mettra pas en veille
        reveillee = True
    if not tour.ssh_ok() and tour.ssh_lan_ok():  # tour allumée mais Tailscale coupé
        tour.relancer_tailscale_tour(log)
    if not tour.lmstudio_ok():  # serveur LM Studio arrêté : on le démarre (sans toucher au reste)
        tour.demarrer_serveur(log)
    return reveillee
