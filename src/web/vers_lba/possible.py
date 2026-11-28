import vers_lba


def possible(ligne):
    """Le bouton a-t-il un sens ? Fiche La Bonne Alternance connue, ou de quoi l'y chercher (SIRET, adresse)."""
    import lba_recherche
    return (vers_lba.fiche_lba(ligne.get("Lien")) or bool(lba_recherche.siret_de(ligne.get("Notes")))
            or bool(str(ligne.get("Lieu") or "").strip()))
