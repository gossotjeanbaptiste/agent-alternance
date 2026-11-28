import json
import os
import time
import avancement


def _ecrire(d):
    f = avancement.fichier()
    tmp = f.with_name(f"{f.name}.{os.getpid()}.tmp")
    for _ in range(5):          # fichier lu au même instant par la page : Windows refuse de le remplacer, on réessaie
        try:
            f.parent.mkdir(parents=True, exist_ok=True)
            tmp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            os.replace(tmp, f)
            return
        except OSError:
            time.sleep(0.05)
    tmp.unlink(missing_ok=True)
