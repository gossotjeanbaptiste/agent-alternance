from agent import materiel


def npu_intel():
    """Nom du NPU Intel (« Intel(R) AI Boost » des Core Ultra) s'il est présent et en état de marche, sinon ""."""
    try:
        r = materiel.subprocess.run(["powershell", "-NoProfile", "-Command",
                            "(Get-PnpDevice -FriendlyName '*AI Boost*' -Status OK -ErrorAction SilentlyContinue)"
                            ".FriendlyName"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    except (OSError, materiel.subprocess.TimeoutExpired):
        return ""
    return next((l.strip() for l in r.stdout.splitlines() if l.strip()), "")
