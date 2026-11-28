from rapport import journal


def resumer(debut, fin):
    """Résumé de l'activité notée dans les journaux entre debut et fin."""
    r = journal.vide()
    for _jour, f in journal.fichiers(debut, fin):
        r["jours"] += 1
        try:
            texte = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for bloc in journal.sections(texte):
            if journal.est_essai(bloc):
                r["essais"] += 1
                continue
            for l in bloc:
                journal.compter_ligne(r, l)
    return r
