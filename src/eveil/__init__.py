"""Le PC reste éveillé pendant une routine (réglage interface.empecher_veille) : Windows ne s'endort pas pour
inactivité — sur batterie, débrancher le chargeur d'un PC inactif l'endormait aussitôt, en pleine rédaction.
Fermer le capot ou appuyer sur le bouton d'alimentation l'endort quand même (agent.serveur redemande alors)."""
CONTINU, SYSTEME = 0x80000000, 0x00000001     # ES_CONTINUOUS, ES_SYSTEM_REQUIRED

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par eveil.nom
from .empecher_veille import empecher_veille  # noqa: E402,F401
