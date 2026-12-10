from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed
import veille_tour


def allumee(tour):
    """La tour répond-elle en SSH (Tailscale ou réseau local, essayés en même temps) ? DELAI_JOIGNABLE au plus :
    quitter ne doit pas traîner. Pas `tailscale status` : une tour qui vient de s'endormir y reste « en ligne »."""
    d = veille_tour.DELAI_JOIGNABLE
    ex = ThreadPoolExecutor(2)
    try:
        essais = [ex.submit(tour.ssh_ok, timeout=d), ex.submit(tour.ssh_lan_ok, timeout=d)]
        return any(f.result() for f in as_completed(essais))
    finally:
        ex.shutdown(wait=False)
