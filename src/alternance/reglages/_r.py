def _r(section, fichier, chemin, libelle, type_, defaut, aide="", choix=None, tour=False):
    return {"section": section, "fichier": fichier, "chemin": chemin, "libelle": libelle, "type": type_,
            "defaut": defaut, "aide": aide, "choix": choix or [], "tour": tour}
