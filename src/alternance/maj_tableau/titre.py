def titre(s, row):
    ent = s.get(row, "Entreprise")
    poste = s.get(row, "Poste") or ""
    mail = s.get(row, "Email") or "pas d'adresse"
    print(f"\n── {ent} — {poste[:50]} ({mail})")
