import os
import shutil


def disk_space() -> str:
    out = []
    for letter in "CDEFG":
        drive = f"{letter}:\\"
        if os.path.exists(drive):
            t, u, f = shutil.disk_usage(drive)
            out.append(f"{drive} libre {f/1e9:.1f} Go / {t/1e9:.1f} Go")
    return "\n".join(out)
