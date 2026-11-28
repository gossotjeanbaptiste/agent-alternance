import re


def depuis_a_contacter(suivi):
    """Feuille « À contacter » : ce que tu y colles est prioritaire."""
    if not suivi.ac:
        return []
    h = {c.value: i for i, c in enumerate(suivi.ac[1]) if c.value}
    out = []
    for r in suivi.ac.iter_rows(min_row=2):
        v = lambda k: r[h[k]].value if k in h and h[k] < len(r) else None  # noqa: E731
        if v("Entreprise") and not v("Traité"):
            out.append({"entreprise": v("Entreprise"), "poste": v("Poste") or "", "lieu": v("Lieu") or "",
                        "contact": v("Contact") or "", "email": (v("Email") or "").strip(),
                        "site": (v("Site") or "").strip(),
                        # SIRET noté dans les infos (ajout depuis la page « Écartées ») : distingue les établissements
                        "siret": next(iter(re.findall(r"SIRET (\d{14})", str(v("Infos") or ""))), ""),
                        "lien": v("Lien") or "", "infos": v("Infos") or "", "source": "Liste perso",
                        "_ligne": (suivi.ac, r[0].row, h.get("Traité"))})
    return out
