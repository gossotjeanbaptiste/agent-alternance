import re
import mails


def destinataire_a_trouver(entreprise):
    """Champ « À » d'un brouillon sans adresse : « Pixelo (adresse à trouver) » <a-trouver@pixelo.invalid>."""
    nom = re.sub(r'["<>\\]', "", str(entreprise or "")).strip() or "Entreprise"
    return f'"{nom} (adresse à trouver)" <{mails.adresse_a_trouver(entreprise)}>'
