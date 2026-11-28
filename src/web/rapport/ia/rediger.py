from datetime import datetime
import rapport
from rapport import ia


def rediger(r, type_="moi"):
    """Fait écrire le rapport au modèle (bloquant). Renvoie le nom du fichier enregistré."""
    import agent
    import chemins  # noqa: F401
    import modele
    agent.ensure_server()
    systeme, consignes = rapport.consignes_ia.consignes(type_)
    texte = ia.nettoyer(modele.llm(consignes + "\n\n=== DONNÉES ===\n" + rapport.contexte_ia.contexte(r, ecole=type_ == "ecole"),
                                system=systeme, temperature=0.4))
    if not texte:
        raise RuntimeError("le modèle n'a rien écrit")
    if type_ == "ecole":       # liste des entreprises contactées : d'après le tableau, jamais d'après le modèle
        texte += "\n\n" + rapport.consignes_ia.annexe(r["t"]["liste_envoyees"])
    nom = f"rapport_{datetime.now():%Y-%m-%d_%H%M}{'_ecole' if type_ == 'ecole' else ''}.md"
    (ia.dossier() / nom).write_text(texte + "\n", encoding="utf-8")
    agent.log(f"📄 Rapport {rapport.consignes_ia.TYPES[type_]} rédigé par le modèle "
              f"({r['debut']:%d/%m/%Y} → {r['fin']:%d/%m/%Y}) : {nom}")
    return nom
