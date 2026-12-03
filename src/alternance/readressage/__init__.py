"""Brouillons « adresse à trouver » réadressés à l'adresse trouvée après coup (import des adresses trouvées par une
IA, fiche ✏️, mise à jour du tableau) : le brouillon déposé sans adresse, adressé à « Entreprise (adresse à
trouver) » <a-trouver@….invalid>, reçoit l'adresse notée dans le tableau. Rien n'est envoyé : seul le destinataire
du brouillon change (Outlook : modifié sur place ; IMAP : copie déposée puis l'ancien à la corbeille).

Fait par l'interface juste après l'import, puis par la routine Relances pour ce qui reste (Outlook fermé…).
"""
from mails import adresse_a_trouver  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_a_trouver  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par readressage.nom
from .paires import paires  # noqa: E402,F401
from .readresser import readresser  # noqa: E402,F401
