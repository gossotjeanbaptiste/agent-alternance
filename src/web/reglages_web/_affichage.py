import json


def _affichage(r, v):
    t = r["type"]
    if t == "liste":
        return "\n".join(str(x) for x in (v or []))
    if t == "json":
        return json.dumps(v, ensure_ascii=False, indent=1)
    if t == "secret":
        return ""
    if t == "oui_non":
        return bool(v)
    return "" if v is None else str(v)
