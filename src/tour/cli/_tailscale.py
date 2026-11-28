import tour


def _tailscale():
    tour.tailscale_local()
    if not tour.ssh_ok():
        tour.relancer_tailscale_tour()
