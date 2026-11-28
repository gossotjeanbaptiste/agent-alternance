import reglages


def etiquette_a_trouver():
    """Libellé Gmail / catégorie Outlook des brouillons dont l'adresse reste à trouver ("" = pas d'étiquette)."""
    return str(reglages.valeur("messagerie.etiquette_a_trouver") or "").strip()
