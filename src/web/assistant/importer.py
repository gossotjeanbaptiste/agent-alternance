import commun
import assistant


def importer(chemin=None):
    """Copie config, données, export LinkedIn et pièces jointes d'une installation existante.
    Le compte de l'interface n'est pas importé (celui qui vient d'être créé reste). Renvoie (ok, message)."""
    base = assistant.chercher_ancienne_installation(chemin)
    if not base:
        return False, "Aucune installation trouvée à cet endroit (il faut un dossier contenant alternance/donnees)."
    copies = assistant._copier_donnees(base)
    if assistant._importer_config_agent(assistant._perso(base)):
        copies.append("config.json")
    assistant._adapter_chemins(base, commun.donnees.DONNEES)
    return True, f"Importé depuis {base} : {', '.join(copies)}."
