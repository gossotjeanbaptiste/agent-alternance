"""Import des adresses trouvées par une IA pour les candidatures « Brouillon (adresse à trouver) » (page À postuler).

- Fichier en retour de « 🤖 Exporter pour une IA » : CSV de l'export avec la colonne « email » remplie, tableau rendu
  par l'IA (« ligne ; entreprise ; email trouvé ; page où il figure ; envoyé »), en Markdown (tableau « | … | »),
  CSV, Excel, OpenDocument ou JSON. Colonnes reconnues d'après leur nom (sans accents ni majuscules).
- Chaque ligne est retrouvée par son numéro dans le tableau de suivi, et vérifiée : même entreprise (nom comparé
  comme pour les doublons : sans accents, majuscules ni forme juridique, « Pixelo SAS » = « Pixelo »), toujours « adresse à trouver », adresse mail valide. Sans numéro : la seule
  candidature « adresse à trouver » de ce nom.
- Adresse trouvée, pas encore envoyée : Email noté, statut « Brouillon » (le brouillon de la messagerie garde son
  destinataire de remplacement : y mettre l'adresse avant d'envoyer ; l'envoi est ensuite reconnu par la routine).
  « envoyé : oui » : statut « Candidaté (mail) », date d'envoi aujourd'hui, relance prévue (comme « ✅ Envoyée »).
  La page où l'adresse figure est ajoutée à Notes. Les autres lignes ne sont pas touchées.
- Comme l'import d'un tableau de suivi : fichier copié tel quel dans « imports » des données, tableau actuel
  sauvegardé à côté avant d'être réécrit d'un seul coup ; rien n'est écrit si aucune adresse n'est retenue.
"""
import importation_suivi  # noqa: F401  (lu par les fonctions du paquet)
import tableau  # noqa: F401  (lu par les fonctions du paquet)

DETAILS_MAX = 8                 # lignes refusées détaillées dans le message (les autres sont seulement comptées)
# colonne lue -> noms possibles, écrits sans accents, majuscules ni ponctuation (voir importation_suivi._norm_entete)
COLONNES = {
    "ligne": ["ligne", "n", "no", "num", "numero", "numero de ligne", "n ligne", "ligne du tableau"],
    "entreprise": ["entreprise", "societe", "company", "nom entreprise", "nom de l entreprise", "raison sociale",
                   "employeur", "etablissement"],
    "email": ["email", "email trouve", "e mail", "e mail trouve", "mail", "mail trouve", "adresse mail",
              "adresse mail trouvee", "adresse e mail", "adresse email", "courriel", "adresse trouvee"],
    "page": ["page", "page ou il figure", "page ou elle figure", "page email", "page source", "source",
             "source de l adresse", "url source", "lien source", "page de l adresse"],
    "envoye": ["envoye", "envoye oui non", "envoye oui ou non", "envoi", "mail envoye", "sent"],
}
LIGNE_EXPLICITE = {"ligne", "numero de ligne", "n ligne", "ligne du tableau"}   # reconnaît un retour de l'export
OUI = {"oui", "o", "yes", "y", "x", "vrai", "true", "1", "envoye", "envoyee", "fait", "ok"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par importation_adresses.nom
from ._lignes_markdown import _lignes_markdown  # noqa: E402,F401
from .lire import lire  # noqa: E402,F401
from ._colonnes import _colonnes  # noqa: E402,F401
from ._envoye import _envoye  # noqa: E402,F401
from .trouvees import trouvees  # noqa: E402,F401
from ._retrouver import _retrouver  # noqa: E402,F401
from ._appliquer import _appliquer  # noqa: E402,F401
from ._noter import _noter  # noqa: E402,F401
from ._message import _message  # noqa: E402,F401
from .importer import importer  # noqa: E402,F401
from .est_fichier_adresses import est_fichier_adresses  # noqa: E402,F401
