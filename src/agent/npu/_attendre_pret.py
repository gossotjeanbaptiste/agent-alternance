import agent
from agent import npu


def _attendre_pret(proc):
    """Attend que le modèle soit prêt sur le NPU (OVMS proc tout juste lancé) : URL du serveur, ou None si OVMS
    s'arrête, ou s'il n'est toujours pas prêt après ATTENTE_MAX_S (il est alors arrêté)."""
    debut = npu.time.time()
    while npu.time.time() - debut < npu.ATTENTE_MAX_S:
        if npu.pret():
            agent.say(f"   Modèle prêt sur le NPU en {npu.time.time() - debut:.0f} s")
            return npu.url()
        if proc.poll() is not None:
            agent.say(f"   ⚠️ OpenVINO s'est arrêté (code {proc.returncode}, détails dans logs/ovms.log)")
            npu._fichier_pid().unlink(missing_ok=True)
            return None
        npu.time.sleep(2)
    agent.say(f"   ⚠️ Modèle toujours pas prêt sur le NPU après {npu.ATTENTE_MAX_S} s : on passe au suivant")
    npu.arreter()
    return None
