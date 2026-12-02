from datetime import date
import export_a_trouver


def en_markdown(fiches, erreur=None):
    """Document à coller dans un chat d'IA : consignes, puis une section par entreprise (lettre comprise)."""
    morceaux = [f"# Candidatures à envoyer : adresses à trouver ({len(fiches)}, export du {date.today():%d/%m/%Y})",
                "", "## Consignes", "", export_a_trouver.CONSIGNES, "", "## Entreprises"]
    if erreur:
        morceaux += ["", f"> Lettres non disponibles : {erreur}"]
    for f in fiches:
        morceaux += ["", f"### Ligne {f['ligne']} — {f['entreprise']}", ""]
        morceaux += [f"- {titre} : {f[cle]}" for cle, titre in export_a_trouver.LIBELLES if f[cle]]
        lettre = f["lettre"].replace("```", "'''")
        morceaux += ["", "Lettre :", "", "```text", lettre or "(lettre introuvable dans la messagerie)", "```"]
    return "\n".join(morceaux) + "\n"
