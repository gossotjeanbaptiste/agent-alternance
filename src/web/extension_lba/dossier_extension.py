import shutil
import extension_lba


def dossier_extension():
    """Dossier à charger dans Chrome (« Charger l'extension non empaquetée »), dans les données de LMAgent : son chemin
    ne change pas d'une version à l'autre. Remis à jour depuis la version installée à chaque appel."""
    import emplacements
    cible = emplacements.dossier("extension_chrome")
    cible.mkdir(parents=True, exist_ok=True)
    for f in extension_lba.SOURCE.iterdir():
        if f.is_file() and f.name != "vue_le.txt" and (not (cible / f.name).exists() or (cible / f.name).read_bytes() != f.read_bytes()):
            shutil.copy2(f, cible / f.name)
    return cible
