import subprocess


def _lmstudio_local_ouvert():
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Bionic.exe", "/NH"],
                       capture_output=True, text=True, errors="replace")
    return "bionic.exe" in r.stdout.lower()
