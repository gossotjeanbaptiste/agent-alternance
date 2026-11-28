import subprocess


def cartes_graphiques():
    """Noms des cartes graphiques de ce PC (Windows)."""
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "(Get-CimInstance Win32_VideoController).Name"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return [l.strip() for l in r.stdout.splitlines() if l.strip()]
