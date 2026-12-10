import csv
import processus


def liste_tasklist():
    """Secours : [(pid, nom du programme)] d'après `tasklist` (plus lent, ~300 ms)."""
    r = processus.subprocess.run(["tasklist", "/NH", "/FO", "CSV"], capture_output=True, text=True,
                                 errors="replace", timeout=10)
    res = []
    for ligne in csv.reader(r.stdout.splitlines()):
        if len(ligne) >= 2 and ligne[1].strip().isdigit():
            res.append((int(ligne[1]), ligne[0]))
    return res
