"""Page « Paramètres » : signature des candidatures par formulaire (La Bonne Alternance, site de l'entreprise)
et choix d'ajouter ou non une signature sous les mails.

Les valeurs sont écrites dans alternance/donnees/config_alternance.json (non versionné) et appliquées
tout de suite au serveur web (sans le redémarrer).
"""
import chemins  # noqa: F401
import commun


FICHIER = commun.donnees.chemin("config_alternance.json")

# (clé, libellé, exemple)
CHAMPS = [
    ("nom", "Nom", "Prénom NOM"),
    ("titre", "Titre", "Étudiant en … à …, en recherche d'alternance"),
    ("telephone", "Téléphone", "+33 6 00 00 00 00"),
    ("email", "Adresse mail", "prenom.nom@exemple.fr"),
    ("linkedin", "LinkedIn", "https://www.linkedin.com/in/…"),
    ("portfolio", "Portfolio", "https://…"),
    ("github", "GitHub", "https://github.com/…"),
]

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par parametres.nom
from .lire import lire  # noqa: E402,F401
from .ajouter_signature import ajouter_signature  # noqa: E402,F401
from .lire_profil import lire_profil  # noqa: E402,F401
from .enregistrer_profil import enregistrer_profil  # noqa: E402,F401
from .lire_interdits import lire_interdits  # noqa: E402,F401
from .enregistrer_interdits import enregistrer_interdits  # noqa: E402,F401
from .enregistrer import enregistrer  # noqa: E402,F401
