import agent
from agent import npu


def arreter():
    """Arrête OVMS s'il a été lancé par le script (numéro de processus noté). Renvoie True s'il a été arrêté."""
    f = npu._fichier_pid()
    try:
        pid = int(f.read_text(encoding="ascii").strip())
    except (OSError, ValueError):
        return False
    f.unlink(missing_ok=True)
    r = npu.subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True, errors="replace")
    if "ovms.exe" not in r.stdout.lower():      # déjà arrêté (ou numéro repris par un autre programme)
        return False
    npu.subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True)
    agent.log("🧹 OpenVINO arrêté (NPU libéré)")
    print("🧹 OpenVINO arrêté (NPU libéré)")
    return True
