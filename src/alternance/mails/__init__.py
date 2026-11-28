"""Petits outils sur les adresses et le texte des mails."""
import reglages


# modifiables dans la page Paramètres (section « Adresses mail »)
DOMAINES_PERSO = set(reglages.valeur("adresses.domaines_perso"))
GENERIQUES = tuple(reglages.valeur("adresses.prefixes_generiques"))


# --- brouillon sans adresse trouvée : le nom de l'entreprise dans le champ « À » --------------------------
# Domaine réservé « .invalid » (RFC 2606) : il ne reçoit jamais de mail, un envoi par oubli échoue aussitôt.
A_TROUVER = ".invalid"

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par mails.nom
from .texte_vers_html import texte_vers_html  # noqa: E402,F401
from .est_adresse import est_adresse  # noqa: E402,F401
from .adresses import adresses  # noqa: E402,F401
from .joindre import joindre  # noqa: E402,F401
from .verifier_adresses import verifier_adresses  # noqa: E402,F401
from .domaine import domaine  # noqa: E402,F401
from .est_generique import est_generique  # noqa: E402,F401
from .adresse_a_trouver import adresse_a_trouver  # noqa: E402,F401
from .destinataire_a_trouver import destinataire_a_trouver  # noqa: E402,F401
from .est_a_trouver import est_a_trouver  # noqa: E402,F401
from .etiquette_a_trouver import etiquette_a_trouver  # noqa: E402,F401
