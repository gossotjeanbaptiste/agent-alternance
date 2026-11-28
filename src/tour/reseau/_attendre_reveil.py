import tour
from tour import reseau


def _attendre_reveil(log):
    """Après le Wake-on-LAN : attend que la tour réponde (signal renvoyé de temps en temps). Vrai si elle répond."""
    debut = tour.time.time()
    while tour.time.time() - debut < reseau.T["attente_reveil_s"]:
        tour.time.sleep(5)
        if tour.time.time() - debut > 30:
            tour.wake_on_lan()  # on renvoie le signal de temps en temps
        if tour.lmstudio_ok() or tour.ssh_ok() or tour.ssh_lan_ok():
            log(f"   ✅ Tour réveillée en {tour.time.time() - debut:.0f} s")
            return True
    log(f"   ⚠️ La tour ne répond pas après {reseau.T['attente_reveil_s']} s "
        "(Wake-on-LAN pas actif, ou réseau injoignable)")
    return False
