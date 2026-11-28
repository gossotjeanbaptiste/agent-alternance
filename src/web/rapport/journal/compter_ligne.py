from rapport import journal


def compter_ligne(r, l):
    """Ajoute au résumé r ce que dit une ligne du journal."""
    if (m := journal.TERMINEE.search(l)):
        r["routines"][m.group(1) or "routine"] += 1
        r["minutes"] += int(m.group(2))
    elif l.startswith("📝"):
        if ": relance" in l:
            r["relances_brouillon"] += 1
        elif "lettre prête" in l:
            r["lettres"] += 1
        else:
            r["candidatures"] += 1
    elif l.startswith("✉️"):
        r["envois_vus"] += 1
    elif l.startswith("🔁"):
        r["relances_vues"] += 1
    elif (m := journal.TYPE_REPONSE.search(l)):
        r["reponses"][m.group(1)] += 1
    elif (m := journal.MACHINE.search(l)):
        r["machines"][m.group(1).strip()] += 1
    elif l.startswith(("⚠️", "❌")) and l not in r["problemes"] and len(r["problemes"]) < journal.NB_PROBLEMES:
        r["problemes"].append(l)
