"""Export des candidatures « Brouillon (adresse à trouver) » pour une IA (agent ou modèle en ligne) : entreprise,
poste, adresse, SIRET, activité, site, fiche La Bonne Alternance, lettre du brouillon. Markdown avec les consignes
(à coller dans un chat), JSON (agents) ou CSV (tableur). LMAgent n'envoie toujours rien lui-même : l'IA trouve les
adresses (et envoie si tu le lui demandes), puis « ✅ Envoyée » dans la page À postuler avec l'adresse utilisée."""
from tableau import ADRESSE_A_TROUVER  # noqa: F401  (lu par les fonctions du paquet)

FORMATS = {"md": ("text/markdown", "md"), "json": ("application/json", "json"), "csv": ("text/csv", "csv")}
CHAMPS = ["ligne", "entreprise", "poste", "adresse", "siret", "activite", "site", "fiche_lba", "lettre"]
LIBELLES = [("poste", "Poste"), ("adresse", "Adresse"), ("siret", "SIRET"), ("activite", "Activité"),
            ("site", "Site"), ("fiche_lba", "Fiche La Bonne Alternance")]   # lignes de l'export Markdown

CONSIGNES = """Tu m'aides à envoyer des candidatures spontanées d'alternance. Pour chaque entreprise ci-dessous, il
manque l'adresse mail de contact.

1. Trouve une adresse mail **réelle** pour candidater : recrutement / RH de préférence, sinon contact général de
   l'établissement indiqué (même ville). Cherche sur le site officiel de l'entreprise (mentions légales, page
   contact, recrutement), sinon dans une source publique fiable. **N'invente jamais d'adresse** et ne devine pas un
   format (prenom.nom@…) : si tu ne trouves rien de sûr, laisse vide.
2. Vérifie que c'est bien la bonne entreprise (SIRET, adresse, activité) et qu'elle est en France.
3. Si je te demande d'envoyer les mails : le corps est la lettre telle quelle (ne la réécris pas), objet
   « Candidature spontanée – alternance » suivi du poste s'il est indiqué, mon CV en pièce jointe (je te le fournis).
4. Rends-moi un tableau avec une ligne par entreprise : ligne ; entreprise ; email trouvé ; page où il figure ;
   envoyé (oui / non). Le numéro de ligne me sert à noter l'envoi dans mon suivi."""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par export_a_trouver.nom
from .fiche import fiche  # noqa: E402,F401
from .entreprises import entreprises  # noqa: E402,F401
from .en_markdown import en_markdown  # noqa: E402,F401
from .en_csv import en_csv  # noqa: E402,F401
from .en_json import en_json  # noqa: E402,F401
from .exporter import exporter  # noqa: E402,F401
