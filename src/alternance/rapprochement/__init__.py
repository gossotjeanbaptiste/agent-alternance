"""À quelle candidature du tableau correspond un mail reçu ?

Par ordre de sûreté :
1. même adresse que celle du tableau ;
2. même domaine (s'il est propre à cette entreprise dans le tableau, et pas une messagerie grand public) ;
3. le nom du domaine de l'entreprise est l'une des parties du domaine de l'expéditeur : outil de support ou de
   recrutement à son nom (« comptanova.com » -> support@comptanova.on.crisp.email) ;
4. un mot distinctif du nom de l'entreprise est dans l'adresse de l'expéditeur, souvent une adresse personnelle
   (« Forgeval Dev » -> marc.forgeval@gmail.com). Ce mot doit faire au moins 5 lettres, ne pas être un mot courant
   et n'appartenir à aucune autre entreprise du tableau.
"""
from mails import DOMAINES_PERSO  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)


MOTS_COURANTS = {"france", "groupe", "group", "services", "service", "solutions", "conseil", "consulting",
                 "informatique", "digital", "numerique", "technologies", "technology", "systemes", "systems",
                 "agence", "studio", "societe", "entreprise", "international", "europe", "software", "logiciels",
                 "reseaux", "reseau", "sante", "formation", "industrie", "partners", "associes", "gestion",
                 "developpement", "consultants", "ingenierie", "mairie", "centre", "region", "ville"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par rapprochement.nom
from .mots_du_nom import mots_du_nom  # noqa: E402,F401
from .mots_distinctifs import mots_distinctifs  # noqa: E402,F401
from ._sans_accents import _sans_accents  # noqa: E402,F401
from ._domaine_du_site import _domaine_du_site  # noqa: E402,F401
from .nom_dans_l_objet import nom_dans_l_objet  # noqa: E402,F401
from .preuves_dans_le_mail import preuves_dans_le_mail  # noqa: E402,F401
from .correspond import correspond  # noqa: E402,F401
