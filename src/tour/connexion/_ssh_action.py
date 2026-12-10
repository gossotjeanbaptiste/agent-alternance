import subprocess
import tour
from tour import connexion


def _ssh_action(commande_ps, quoi, log=connexion._print):
    try:
        r = tour.ssh(commande_ps)
    except subprocess.TimeoutExpired:
        log(f"   ✅ {quoi} (la connexion s'est coupée, c'est normal)")
        return True
    err = (r.stderr or "").lower()
    if r.returncode == 0:
        log(f"   ✅ {quoi}")
        return True
    if "(1190)" in err or "(1190)" in (r.stdout or ""):     # shutdown : un arrêt est déjà programmé
        log("   ✅ Un arrêt de la tour est déjà programmé")
        return True
    if r.returncode == 255 and ("closed" in err or "reset" in err):  # la tour s'endort / s'éteint
        log(f"   ✅ {quoi} (la connexion s'est coupée, c'est normal)")
        return True
    if "permission denied" in err or "publickey" in err:
        log("   ❌ SSH refuse la connexion : la clé du ThinkPad n'est pas installée sur la tour (voir le guide)")
    elif "timed out" in err or "could not resolve" in err or "refused" in err:
        log("   ❌ SSH injoignable : la tour est éteinte, ou le serveur OpenSSH n'y est pas installé (voir le guide)")
    else:
        log(f"   ❌ Échec ({quoi}) : {(r.stderr or r.stdout).strip()[:300]}")
    return False
