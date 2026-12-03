import emplacements
import subprocess
import time
from chrome import session


def _lancer(exe=None, profil="chrome"):
    """exe : un autre navigateur bâti sur Chromium (Edge, Brave…), piloté de la même façon, avec son propre profil."""
    exe = exe or session.trouver_chrome()
    if not exe:
        raise session.ChromeIntrouvable("Google Chrome introuvable sur ce PC : installe-le, ou remplis le formulaire à la main.")
    profil = emplacements.dossier(profil)
    profil.mkdir(parents=True, exist_ok=True)
    # fenêtre normale (pas de CREATE_NO_WINDOW pour une appli à fenêtre), qui survit à LMAgent ; pas de
    # --remote-allow-origins : notre client n'envoie pas d'en-tête Origin, une page web (qui en envoie un) est refusée
    subprocess.Popen([str(exe), f"--remote-debugging-port={session.PORT}",
                      f"--user-data-dir={profil}", "--no-first-run", "--no-default-browser-check", "about:blank"],
                     close_fds=True)
    for _ in range(40):
        if session._chrome_pret():
            return
        time.sleep(0.5)
    raise session.ChromeIntrouvable("Le navigateur ne répond pas sur son port de pilotage : ferme ses fenêtres ouvertes par LMAgent et réessaie.")
