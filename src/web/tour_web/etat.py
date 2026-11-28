import subprocess
import tour_web


def etat():
    ts = subprocess.run([r"C:\Program Files\Tailscale\tailscale.exe", "status"], capture_output=True,
                        text=True, errors="replace", creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    return {"lmstudio": tour_web.tour.lmstudio_ok(), "ssh": tour_web.tour.ssh_ok(), "ssh_lan": tour_web.tour.ssh_lan_ok(),
            "tailscale": ts.returncode == 0 and "stopped" not in ts.stdout.lower()}
