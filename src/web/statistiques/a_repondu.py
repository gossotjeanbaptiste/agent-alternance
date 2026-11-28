import re
import statistiques


def a_repondu(l):
    """L'entreprise a répondu : statut de réponse, ou vraie réponse notée (« Dernière réponse » sans [automatique]),
    même si la ligne est passée ensuite à « Abandonné » ou « Sans réponse »."""
    if l.get("Statut") in statistiques.REPONDU:
        return True
    m = re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2} \[(\w+)\]", str(l.get("Dernière réponse") or ""))
    return bool(m) and m.group(1) != "automatique"
