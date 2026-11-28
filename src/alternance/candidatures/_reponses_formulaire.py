import reponses
import candidatures


def _reponses_formulaire(o, statut):
    """Le formulaire La Bonne Alternance (offre ou candidature spontanée) pose aussi trois questions : réponses prêtes."""
    if reponses.questions_attendues(statut, o.get("poste")):
        try:
            reponses.enregistrer(o["lien"], reponses.rediger_reponses(o))
        except Exception as e:
            candidatures.say(f"   ⚠️ {o['entreprise']} : réponses du formulaire non écrites ({e})")
