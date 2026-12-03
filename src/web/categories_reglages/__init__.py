"""Page Paramètres : menu à gauche. Chaque catégorie regroupe des sections de reglages.py (titres inchangés) ;
les réglages très techniques vont dans « Avancé » (avec le titre de leur section), les fichiers de signature dans
« Signatures ». Un réglage apparaît dans une seule catégorie (vérifié par les tests)."""

# (clé, icône, titre, sections de reglages.py) ; profil, signatures et compte ont aussi leurs formulaires à eux
CATEGORIES = [
    ("profil", "👤", "Mon profil", []),
    ("signatures", "✍️", "Signatures", []),
    ("candidatures", "📨", "Candidatures et relances", ["Candidatures et relances", "Candidatures faites ailleurs", "Fichiers"]),
    ("recherche", "🔎", "Recherche d'entreprises", ["La Bonne Alternance", "Entreprises proches (annuaire)", "Alertes LinkedIn","Sites des entreprises",
                                                    "Adresses mail"]),
    ("formulaire", "🎓", "Formulaire La Bonne Alternance", ["Formulaire La Bonne Alternance prérempli",
                                                               "Questions du formulaire La Bonne Alternance"]),
    ("messagerie", "📬", "Messagerie", ["Messagerie"]),
    ("modele", "🧠", "Modèle et tour", ["Rédaction par le modèle", "Agent et modèle", "Tour"]),
    ("interface", "🖥️", "Interface et compte", ["Interface", "Mises à jour"]),
    ("avance", "⚙️", "Avancé", []),
]
SIGNATURES = {"signature_html", "messagerie.imap.signature_html"}
AVANCES = {
    "sites.pages_max", "sites.attente_recherche_s", "sites.annuaires", "sites.mots_contact", "sites.pages_classiques",
    "adresses.domaines_perso", "adresses.prefixes_generiques", "alertes_linkedin.expediteurs",
    "la_bonne_alternance.demi_distance_km", "la_bonne_alternance.poids_min", "la_bonne_alternance.recherches_site_max",
    "la_bonne_alternance.jours_recherche_site",
    "outlook.chemins_exe", "outlook.attente_ouverture_s", "outlook.garde_minutes", "suivi_ailleurs.mots_postes",
    "interface.cache_lettres_minutes", "lms_local", "serveurs", "dossiers_autorises", "powershell_en_auto", "etapes_max",
    "gpu", "contexte", "afficher_reflexion", "mises_a_jour_depot", "npu_installation_auto",
}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par categories_reglages.nom
from .categorie_de import categorie_de  # noqa: E402,F401
from .categories import categories  # noqa: E402,F401
