"""Le site d'une entreprise est-il bien celui d'une entreprise en France ?

- extension française (.fr, outre-mer, .bzh, .paris…) : oui ;
- extension d'un autre pays (.lu, .be, .ch, .de, .us, .uk, .ca…) : non ;
- extension neutre (.com, .net, .eu, .io…) : oui seulement avec une preuve française dans les pages lues :
  code postal ou ville de l'entreprise, téléphone français (+33 ou 10 chiffres), SIRET / SIREN / RCS.
  Un site simplement écrit en français ne suffit pas (Belgique, Suisse, Luxembourg, Québec…).
"""
import re

TLD_FRANCE = {"fr", "re", "gp", "mq", "gf", "yt", "pm", "nc", "pf", "wf", "tf", "bl", "mf",
              "bzh", "paris", "alsace", "corsica", "bretagne"}
# extensions à deux lettres utilisées partout comme des extensions neutres (pas un pays en pratique)
DEUX_LETTRES_NEUTRES = {"eu", "io", "co", "ai", "me", "tv", "fm", "ly", "cc", "gg", "to", "app"}
PAYS = {"lu": "Luxembourg", "be": "Belgique", "ch": "Suisse", "de": "Allemagne", "us": "États-Unis",
        "uk": "Royaume-Uni", "ca": "Canada", "it": "Italie", "es": "Espagne", "nl": "Pays-Bas", "pt": "Portugal",
        "ma": "Maroc", "tn": "Tunisie", "dz": "Algérie", "sn": "Sénégal", "ci": "Côte d'Ivoire", "mc": "Monaco",
        "at": "Autriche", "ie": "Irlande", "pl": "Pologne", "in": "Inde", "cn": "Chine", "jp": "Japon"}

# preuves d'une adresse ou d'une entreprise française
TEL_FRANCE = re.compile(r"(?:\+33|0033)\s?\(?0?\)?\s?[1-9](?:[\s.-]?\d{2}){4}\b|\b0[1-9](?:[\s.-]?\d{2}){4}\b")
# (le RCS existe aussi au Luxembourg : « R.C.S. Luxembourg B123456 » ne compte pas)
REGISTRE = re.compile(r"\b(?:siret|siren|n°\s?tva\s?intracom\w*\s?:?\s?fr\d|"
                      r"r\.?\s?c\.?\s?s\b(?![.\s]*(?:de\s+)?luxembourg))", re.I)
# indices d'un autre pays (affichés dans la raison quand il n'y a aucune preuve française)
ETRANGER = [(re.compile(r"\+352|\bL-\d{4}\b|\bluxembourg\b", re.I), "Luxembourg"),
            (re.compile(r"\+32\b|\bB-\d{4}\b|\bbelgique\b|\bbelgium\b", re.I), "Belgique"),
            (re.compile(r"\+41\b|\bCH-\d{4}\b|\bsuisse\b|\bswitzerland\b", re.I), "Suisse"),
            (re.compile(r"\+1[\s(-]|\bunited states\b|\busa\b|\bU\.S\.A\.?", re.I), "États-Unis"),
            (re.compile(r"\+44\b|\bunited kingdom\b", re.I), "Royaume-Uni")]

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par pays.nom
from ._ascii import _ascii  # noqa: E402,F401
from .extension import extension  # noqa: E402,F401
from .pays_de_l_extension import pays_de_l_extension  # noqa: E402,F401
from .preuves_francaises import preuves_francaises  # noqa: E402,F401
from .indices_etrangers import indices_etrangers  # noqa: E402,F401
from .verdict import verdict  # noqa: E402,F401
