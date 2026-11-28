import tour
from tour import cli


def _etat():
    def ok(b):
        return "✅ joignable" if b else "❌ injoignable"
    print(f"LM Studio de la tour         : {ok(tour.lmstudio_ok())}")
    print(f"SSH de la tour (Tailscale)   : {ok(tour.ssh_ok())}")
    if cli.T.get("ssh_lan"):
        print(f"SSH de la tour (réseau local): {ok(tour.ssh_lan_ok())}")
