import extension_lba


def etat():
    """{"dossier", "vue_le"} pour la page À postuler : dossier à charger dans Chrome (remis à jour) et dernière fois
    que l'extension s'est signalée ("" si jamais : pas encore installée)."""
    try:
        dossier = str(extension_lba.dossier_extension())
    except OSError:
        dossier = ""
    try:
        vue = extension_lba._fichier_presence().read_text(encoding="utf-8").strip()
    except OSError:
        vue = ""
    return {"dossier": dossier, "vue_le": vue}
