"""Import d'un tableau de suivi tenu ailleurs (page Suivi, assistant de premier lancement).

- N'importe quel format courant : Excel (.xlsx, .xlsm), OpenDocument (.ods, LibreOffice), CSV / texte (virgule,
  point-virgule ou tabulation ; UTF-8 ou Windows), JSON (liste d'objets). Le format est reconnu par le contenu,
  pas seulement par l'extension.
- Mis au format de LMAgent : colonnes reconnues d'après leur nom (« Société » -> Entreprise, « Ville » -> Lieu…),
  statuts traduits (« Envoyé », « Refusé », « Entretien »…), dates relues ; une colonne inconnue, un statut ou une
  date non reconnus ne sont jamais perdus : ils vont dans Notes. Les entreprises déjà suivies ne sont pas reprises.
- Le fichier envoyé est d'abord copié tel quel dans le dossier « imports » des données (jamais modifié : en cas
  de problème de lecture, c'est à lui qu'on revient), et le tableau actuel y est sauvegardé avant d'être réécrit.
"""
import tableau  # noqa: F401  (lu par les fonctions du paquet)

TAILLE_MAX = 20 * 1024 * 1024
DOSSIER = "imports"             # dans le dossier des données (donnees.chemin)
LIGNES_ENTETE = 15              # l'en-tête est cherché dans les premières lignes (titre au-dessus, lignes vides…)
# colonne de LMAgent -> noms possibles ailleurs, écrits sans accents, majuscules ni ponctuation (voir _norm_entete)
SYNONYMES = {
    "Entreprise": ["entreprise", "societe", "company", "organisation", "employeur", "structure", "nom entreprise",
                   "nom de l entreprise", "raison sociale", "compagnie", "etablissement", "boite"],
    "Poste": ["poste", "intitule", "intitule du poste", "offre", "emploi", "job", "titre", "metier", "position", "role"],
    "Lieu": ["lieu", "ville", "localisation", "adresse", "location", "localite", "commune"],
    "Source": ["source", "origine", "plateforme", "canal", "via", "trouve sur", "site d annonce"],
    "Lien": ["lien", "url", "lien offre", "lien de l offre", "link", "annonce", "site", "site web"],
    "Contact": ["contact", "interlocuteur", "recruteur", "nom contact", "nom du contact", "personne", "referent"],
    "Email": ["email", "e mail", "mail", "adresse mail", "adresse e mail", "courriel", "mail contact"],
    "Téléphone": ["telephone", "tel", "phone", "numero", "numero de telephone", "portable"],
    "Statut": ["statut", "etat", "status", "avancement", "etape", "resultat", "situation"],
    "Date envoi": ["date envoi", "date d envoi", "date candidature", "date de candidature", "envoye le", "postule le",
                   "date postulation", "date", "candidature le"],
    "Dernière action": ["derniere action", "date derniere action", "mise a jour", "maj", "derniere mise a jour"],
    "Relance prévue": ["relance prevue", "date relance", "date de relance", "prochaine relance", "a relancer le"],
    "Nb relances": ["nb relances", "nombre de relances", "relances", "nb de relances"],
    "Dernière réponse": ["derniere reponse", "reponse", "date reponse", "date de reponse", "retour"],
    "Notes": ["notes", "note", "commentaire", "commentaires", "remarques", "remarque", "observations", "infos",
              "details", "description"],
    "Date ajout": ["date ajout", "ajoute le", "date creation", "cree le"],
}
DATES = ("Date ajout", "Date envoi", "Dernière action", "Relance prévue", "Dernière réponse")
FORMATS_DATE = ("%d/%m/%Y", "%d/%m/%y", "%Y-%m-%d", "%d-%m-%Y", "%d.%m.%Y", "%Y/%m/%d", "%d/%m/%Y %H:%M",
                "%d/%m/%Y %H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par importation_suivi.nom
from ._norm_entete import _norm_entete  # noqa: E402,F401
from .colonnes import colonnes  # noqa: E402,F401
from ._ligne_entete import _ligne_entete  # noqa: E402,F401
from ._date import _date  # noqa: E402,F401
from .statut_lmagent import statut_lmagent  # noqa: E402,F401
from ._valeur import _valeur  # noqa: E402,F401
from ._ligne_lmagent import _ligne_lmagent  # noqa: E402,F401
from .convertir import convertir  # noqa: E402,F401
from ._lignes_xlsx import _lignes_xlsx  # noqa: E402,F401
from ._lignes_ods import _lignes_ods  # noqa: E402,F401
from ._lignes_csv import _lignes_csv  # noqa: E402,F401
from ._lignes_json import _lignes_json  # noqa: E402,F401
from .lire_fichier import lire_fichier  # noqa: E402,F401
from .copier_original import copier_original  # noqa: E402,F401
from ._sauvegarder_tableau import _sauvegarder_tableau  # noqa: E402,F401
from ._ajouter_sans_doublon import _ajouter_sans_doublon  # noqa: E402,F401
from .importer import importer  # noqa: E402,F401
