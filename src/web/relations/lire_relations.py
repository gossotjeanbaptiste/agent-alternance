import relations


def lire_relations():
    if not relations.FICHIER.exists():
        return None
    return relations._lire_texte(relations.FICHIER.read_text(encoding="utf-8", errors="replace")) or []
