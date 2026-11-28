import subprocess


def _outlook_lance():
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq OUTLOOK.EXE", "/NH"],
                       capture_output=True, text=True, errors="replace")
    return "OUTLOOK.EXE" in r.stdout.upper()
