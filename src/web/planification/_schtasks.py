import planification


def _schtasks(*args):
    return planification.subprocess.run(["schtasks", *args], capture_output=True, text=True, encoding=planification._encodage(),
                          errors="replace", creationflags=planification.SANS_FENETRE)
