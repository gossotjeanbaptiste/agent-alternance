import subprocess
import tour_web


def etat():
    ts = subprocess.run([r"C:\Program Files\Tailscale\tailscale.exe", "status"], capture_output=True,
                        text=True, errors="replace", creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    t = tour_web.tour
    ssh, lan = t.ssh_ok(), t.ssh_lan_ok()
    w = t.etat_windows() if ssh or lan else None    # session ouverte ? mise à jour en attente ? (lecture seule)
    return {"lmstudio": t.lmstudio_ok(), "ssh": ssh, "ssh_lan": lan,
            "tailscale": ts.returncode == 0 and "stopped" not in ts.stdout.lower(),
            "session": w["session"] if w else None, "maj": bool(w and w["maj"])}
