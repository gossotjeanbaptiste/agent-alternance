import json
import boucle


def transmettre(etat):
    """Laisse au passage suivant ce que ce passage garde ouvert."""
    f = boucle.fichier()
    if f is None:
        return
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(etat, ensure_ascii=False), encoding="utf-8")
