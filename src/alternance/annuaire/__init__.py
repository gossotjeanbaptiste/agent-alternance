"""Entreprises proches, qu'elles recrutent ou non : Annuaire des entreprises de l'État
(recherche-entreprises.api.gouv.fr, gratuit, sans clé). Toutes les entreprises actives des activités choisies
(réglage « annuaire.naf »), avec au moins « annuaire.effectif_min » salariés, dont un établissement est à moins de
« annuaire.rayon_km » d'un point de départ (« annuaire.points »). Les départements à interroger sont trouvés tout
seuls autour des points de départ (geo.api.gouv.fr), sauf si « annuaire.departements » les donne : alors tous ces
départements, sans limite de distance. Les plus proches passent en premier."""
import reglages  # noqa: F401  (lu par les fonctions du paquet)
import sources  # noqa: F401  (distance entre deux points)
from commun import say  # noqa: F401

URL_RECHERCHE = "https://recherche-entreprises.api.gouv.fr/search"
URL_COMMUNES = "https://geo.api.gouv.fr/communes"
PAGES_MAX = 200      # 25 entreprises par page (Grand Est entier : ~75 pages)
PAUSE_S = 0.2        # l'API accepte 7 requêtes par seconde
# tranches d'effectif salarié de l'Insee : code -> nombre minimal de salariés de la tranche
TRANCHES = {"01": 1, "02": 3, "03": 6, "11": 10, "12": 20, "21": 50, "22": 100, "31": 200, "32": 250, "41": 500,
            "42": 1000, "51": 2000, "52": 5000, "53": 10000}
# libellés des activités (l'API ne donne que le code) : redonnés au modèle comme « Activité : … »
ACTIVITES = {"62.01Z": "Programmation informatique", "62.02A": "Conseil en systèmes et logiciels informatiques",
             "62.02B": "Tierce maintenance de systèmes et d'applications informatiques",
             "62.03Z": "Gestion d'installations informatiques", "62.09Z": "Autres activités informatiques",
             "58.21Z": "Édition de jeux électroniques", "58.29A": "Édition de logiciels système et de réseau",
             "58.29B": "Édition de logiciels outils de développement et de langages",
             "58.29C": "Édition de logiciels applicatifs",
             "63.11Z": "Traitement de données, hébergement et activités connexes", "63.12Z": "Portails Internet"}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par annuaire.nom
from .lire_json import lire_json  # noqa: E402,F401
from .points import points  # noqa: E402,F401
from .autour import autour  # noqa: E402,F401
from .departements import departements  # noqa: E402,F401
from .tranches import tranches  # noqa: E402,F401
from .resultats import resultats  # noqa: E402,F401
from .proches import proches  # noqa: E402,F401
from .nom_entreprise import nom_entreprise  # noqa: E402,F401
from .candidat import candidat  # noqa: E402,F401
from .depuis_annuaire import depuis_annuaire  # noqa: E402,F401
