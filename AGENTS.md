# AGENTS.md — repères pour les assistants de code

Agent IA local (LM Studio + Qwen3.5 9B) et routine de recherche d'alternance : candidatures et relances
écrites par le modèle, déposées en **brouillon** (Outlook classique ou Gmail/IMAP), suivi dans un tableau Excel,
interface web locale (Flask). Distribué aussi en version installée (`LMAgent.exe` + installeur `.msi`, mises à jour
automatiques). Le mode d'emploi complet est dans `README.md` ; ce fichier dit comment travailler dans le dépôt et
où en est le projet.

## Règles à respecter

- **À CHAQUE mise à jour, OBLIGATOIREMENT, `AGENTS.md` et `docs/CHANGELOG.md` sont mis à jour dans le même commit**
  (sans exception, même pour un petit changement) :
  - `AGENTS.md` : tout ce que le changement rend faux ou incomplet (règles, tableau « Où est quoi », fonctionnement,
    « Où on en est ») ;
  - `docs/CHANGELOG.md` : une ligne dans la section « À venir » en haut (ce qui change pour l'utilisateur, en français
    simple ; un changement sans effet visible y est noté aussi, brièvement). À la publication d'une version, ces lignes
    deviennent la ligne de la version (voir « Historique des versions obligatoire » plus bas).
- **Ne jamais envoyer de mail** : le script ne fait que des brouillons. Pas d'envoi différé posé par le script non plus
  (l'utilisateur planifie lui-même dans le nouvel Outlook ou Gmail).
- **Français** partout : code, commentaires, messages, journal, README, commits.
- **Petits fichiers** : un module par sujet ; à la racine seulement `lmagent.py` (lanceur de 3 lignes gardé pour les
  tâches planifiées et raccourcis : fait comme `python src`), le point d'entrée dans `src/lmagent/` ; **tout le code Python est dans `src/`** : `src/alternance/` (scripts des routines et
  leurs modules), `src/web/` (`app/` et les modules de l'interface) ; hors de `src/` restent les données
  (`alternance/donnees/`), les pages (`web/templates/`, `web/static/`, `web/extension/`), `installeur/`, `outils/`, la documentation (`docs/` : `GUIDE.md`, `CHANGELOG.md`, `GUIDE_TOUR.md` ; à la racine seulement `README.md`, `AGENTS.md`, `CLAUDE.md`). Viser **moins de ~150 lignes**
  par fichier : un sujet qui grossit devient un **dossier** (paquet Python) de petits modules, sous le même nom
  (`src/agent/`, `src/tour/`, `src/alternance/imap/`, `sites/`, `suivi/`, `tableau/`). Son `__init__.py` ré-exporte
  tout ce que le reste du code utilise : `import tableau`, `agent.CONFIG`, `suivi.mettre_a_jour` marchent comme avant.
- **Une fonction par fichier** (tout `src/`, vérifié par `tests/test_structure.py` ; seuls `src/web/chemins.py`, `src/version.py` et `src/tour/config.py` n'ont pas de fonction) : chaque module devient un **paquet du même nom** (ou un sous-dossier), un fichier par fonction ou par classe, nommé comme elle (une classe en minuscules séparées par « _ » : `Suivi` → `suivi.py`) ; fonctions de ~30 lignes au plus. Le `__init__.py` garde la docstring, les constantes et l'état (`ETAT`, `LOGS`…) et ré-exporte chaque fonction (`from .f import f`). Dans les fichiers, tout ce qui vient du paquet (autres fonctions, constantes, état, noms importés d'un module du projet) se lit **par le paquet au moment de l'appel** (`ia.ETAT`, `journal.fichiers(...)`), jamais par une copie locale : un test remplace ainsi une valeur à un seul endroit (`monkeypatch.setattr(rapport.ia, "ETAT", ...)`). Un sous-dossier ne porte pas le nom d'une de ses fonctions, ni d'un module existant ailleurs (`tableau`, `suivi`…). L'installeur trouve tous les fichiers tout seul (`installeur/modules_du_code.py`, vérifié par `tests/test_installeur.py`).
- **Paquets avec un état partagé** (`agent`, `tour`, `sites`) : l'état vit dans `__init__.py`, et les modules du paquet
  le lisent **et s'appellent entre eux** par le paquet (`agent.CONFIG`, `agent._api(...)`, `tour.ps_distant(...)`,
  `sites._lire(...)`), jamais par une copie locale : un test remplace ainsi une valeur ou une fonction à un seul
  endroit (`monkeypatch.setattr(agent, "_api", ...)`). Dans `imap`, `suivi`, `tableau`, imports relatifs simples ;
  pour simuler le modèle dans `suivi`, remplacer `llm_json` / `llm` dans `suivi.classement` / `suivi.relance`.
- **Deux branches à garder synchronisées** : `main` (avec « la tour », PC distant à carte graphique, via Tailscale/SSH/
  Wake-on-LAN) et `local-simple` (100 % local : pas de `src/tour/`, pas de `docs/GUIDE_TOUR.md`, pas de page Tour).
  Tout changement pertinent va sur les deux (commit sur `main`, puis cherry-pick sur `local-simple`). Le `README.md`
  et, dans `src/agent/`, `__init__.py`, `serveur/`, `liberation/` et `lmstudio/` diffèrent entre les branches : en cas de conflit, garder la version de la branche et y réappliquer
  la modification. Un changement qui ne concerne que la tour reste sur `main`.
- **Récupérer avant de travailler** (`git fetch`) : un autre PC pousse aussi sur les deux branches.
- **Aucun secret ni donnée personnelle dans git** : configs réelles, profil, tableau, export LinkedIn, CV restent
  hors du dépôt (voir `.gitignore`). Chercher les secrets avant chaque commit. Les exemples restent génériques
  (villes d'exemple autour de Lyon ou Grenoble, `utilisateur@nom-de-la-tour`, `toi@gmail.com`…).
- **Jamais de vrais noms** : après un diagnostic sur les vraies données (tableau, mails), ne reprendre dans le code,
  les tests, les commentaires ou les messages de commit **aucun** nom d'entreprise ou de personne réelle, ni adresse :
  transposer en noms inventés (Forgeval Dev, Comptanova, Pixelo, Lambert-Morel…).
  **Exception connue, à ne pas toucher** : trois noms réels sont déjà publiés depuis le 13/11 — Opticod, E.S.I. France
  et N Tech Services (dans `tests/test_sites.py`, `tests/test_pays.py` et deux commentaires de `src/alternance/sites/`
  `noms/_mots_nom.py` / `recherche/_bases.py`). Les laisser tels quels : ne pas les renommer, ne pas les supprimer, ne pas les signaler
  comme une erreur à corriger. Cette exception ne vaut que pour eux : tout nouveau nom reste interdit.
- **Tests sans effet de bord** : mode `--essai` (rien n'est écrit), copie du tableau pour tester une écriture,
  faux modèle (`llm_json` remplacé) pour tester les consignes. Ne pas faire tourner le modèle sur le processeur
  du portable ; ne pas utiliser la tour si elle est occupée (le script vérifie sa carte graphique) ; ne jamais la
  mettre en veille sans demander. Un diagnostic sur la tour ou sur la messagerie réelle se fait en lecture seule.
- **Pas de valeur en dur** : tout réglage utile à l'utilisateur est décrit dans `src/alternance/reglages/`
  (section, libellé, type, défaut, aide), lu dans le code avec `reglages.valeur("chemin")` et modifiable dans la page
  Paramètres. Seuls les détails techniques (délais réseau, tailles de lecture, noms des statuts) restent dans le code.
- **Tests** : `python -m pytest` (dossier `tests/`, socle dans `tests/conftest.py` : données temporaires via
  `LMAGENT_DONNEES` / `LMAGENT_DOSSIER`, réseau bloqué, modèle / messagerie simulés, config remise à zéro après chaque
  test). Toute nouvelle fonction testable reçoit ses tests ; ne pas tester la tour ni la connexion au serveur
  LM Studio. **Ne committer que si toute la suite passe** (vérifier le code de sortie, pas seulement la dernière ligne).
  Les scripts JavaScript des pages sont vérifiés par Node.js (`tests/test_javascript.py`) : un seul retour à la ligne
  dans une chaîne casse tout le script d'une page.
- **Chemins** : ne jamais construire un chemin de fichier personnel à partir du dossier du code ; passer par
  `src/emplacements/` (config, journaux, workspace, LinkedIn…) ou `donnees.chemin()` / `commun.chemin_tableau()`.
- **Enregistrements** : le tableau (`Suivi.enregistrer_sur`) et `reponses_lba.json` sont écrits à côté puis remplacés
  d'un seul coup (une routine annulée ne laisse jamais un fichier à moitié écrit) ; garder ce principe.
- **Tour facultative** : réglage `utiliser_tour` (config.json) ; désactivée, seul « ce PC » est utilisé et tout ce qui
  concerne la tour est caché (`agent.utiliser_tour()`, `tour_web.disponible()`).
- **Interface web** : uniquement sur 127.0.0.1, connexion obligatoire (`src/web/auth/` : un seul compte,
  mot de passe haché dans `acces_interface.json` du dossier de données), jeton exigé pour chaque action. Après une
  modification du code, l'interface en cours doit être redémarrée (Quitter par l'icône ou ⏻, puis relance).
- **Remplacements de texte** : passer par l'outil Edit ou un script Python écrit dans un fichier (un heredoc bash mange
  les antislashs et casse le code Python ou les chemins Windows).

## Où est quoi

| Chemin | Contenu |
|---|---|
| `src/lmagent/`, `src/__main__.py`, `lmagent.py` | point d'entrée unique, lancé par `python src` (devient `LMAgent.exe`) ; `lmagent.py` à la racine : lanceur de 3 lignes (tâches planifiées, raccourcis) ; interface, `--routine <nom>` (`--fois N`, `--essai`), `--postuler`, `--maj-tableau`, `--agent` ; `commande_soi()` pour se relancer (toujours `python lmagent.py` depuis le code : chemin stable) ; sortie en UTF-8 ligne par ligne, dans `logs/` quand il n'y a pas de console |
| `src/emplacements/` | où vivent les fichiers personnels : `perso/` du projet (lancé depuis le code ; les anciens fichiers de la racine y sont rangés au démarrage), `%APPDATA%\LMAgent` (version installée) ou `LMAGENT_DOSSIER` (tests) ; données de la routine dans `alternance/donnees/` (code) ou `donnees/` (installée) |
| `src/agent/` | agent en chat / tâches : état et journal (`__init__`), outils (`fichiers`, `outils`), LM Studio (`lmstudio`, `moteur` : moteur CUDA / Vulkan / processeur), choix du serveur tour puis ce PC (`serveur`), niveaux de ce PC (`local`, `materiel`), NPU Intel par OpenVINO (`npu`, `npu_installation`), déchargement et fermeture à la fin (`liberation`), chat et ligne de commande (`conversation`) |
| `src/agent/local/`, `materiel/`, `npu/`, `npu_installation/` | **ordre des machines** : (1) la tour (main), puis sur ce PC, réglage `ordre_ce_pc` : (2) carte graphique dédiée (NVIDIA, AMD RX, Intel Arc A/B ; reconnue par son nom — la carte des Core Ultra s'appelle aussi « Arc » mais est intégrée), (3) NPU Intel « AI Boost » par **OpenVINO Model Server** (`ovms.exe` sans fenêtre sur 127.0.0.1:8771, API `/v3`, prêt quand `/v2/models/<nom>/ready` répond 200 ; requête adaptée par `npu.adapter` : nom du modèle, réflexion coupée par `chat_template_kwargs`), (4) carte graphique du processeur (Vulkan), (5) processeur (`--gpu off`). Niveau absent sauté, niveau qui échoue → suivant ; en cours de route, `post_chat` bascule sur les **suivants** seulement (`agent.ECARTES`). OVMS et le modèle (~5 Go) téléchargés une fois dans `%LOCALAPPDATA%\LMAgent\openvino` (`emplacements.gros_fichiers`, empreinte d'OVMS vérifiée) ; démarrer OVMS avec `--model_path` (avec `--source_model` sans `--target_device`, il régénère le graphe et prend la carte graphique) ; arrêté à la fin d'après son numéro de processus noté (`ovms.pid`), aussi par l'annulation d'une routine |
| `src/sans_fenetre/` | activé par `lmagent.main` : sans console (exe installé), toute commande lancée (tasklist, powershell, lms…) reçoit CREATE_NO_WINDOW — plus de terminal qui clignote pendant une routine |
| `src/chrome/` | pilotage de Google Chrome sans dépendance (protocole DevTools, client WebSocket en bibliothèque standard) : profil à part (dossier `chrome` des données), port 9333 sur 127.0.0.1, fenêtre laissée ouverte |
| `src/boucle/` | routine en plusieurs passages : modèle et LM Studio gardés ouverts jusqu'au dernier passage (fichier d'état partagé) ; `premier_passage()` (`LMAGENT_PASSAGE`) : les lignes 🚫 « hors informatique écartées » de La Bonne Alternance ne sont affichées qu'au premier passage (toujours notées dans `entreprises_refusees.csv`) |
| `src/avancement/` | avancement en direct de la routine en cours (`taches/avancement.json` : pid, passage, étape, entreprise k/n, journal) : `lmagent.routine` le commence / le finit, `commun.etape()` le met à jour pendant un passage (la ligne « ⏳ … » va seulement dans le journal de la routine, pas dans le journal du jour compté par le Rapport) ; lu par la page Routines chaque seconde, **routine programmée comprise** (`routines.externe()` : pid vérifié par tasklist, LMAgent ou Python seulement) ; une routine programmée compte dans `routines.en_cours()` (tableau protégé, annulable) |
| `src/tour/` (main) | pilotage de la tour : réglages (`config`), SSH (`connexion`), LM Studio ouvert par une tâche planifiée dans la session (`lmstudio`) et diagnostic en lecture seule en cas d'échec (`diagnostic`), Tailscale / Wake-on-LAN / réveil (`reseau`), carte graphique occupée (`gpu`), veille / arrêt (`alimentation`), `python src\tour <commande>` (`cli`) ; `docs/GUIDE_TOUR.md` pour l'installer |
| `src/version.py`, `src/mise_a_jour/` | numéro de version (remplacé par le tag à la publication) ; mises à jour automatiques de la version installée (GitHub Releases, empreinte SHA-256, `msiexec /passive` lancé par un PowerShell sans fenêtre — jamais `DETACHED_PROCESS`, qui le fait quitter sans rien faire) ; lancé depuis le code, le bouton « Vérifier maintenant » passe par `src/maj_code/` : `git pull --ff-only` (refusé si des fichiers suivis sont modifiés ou si une routine tourne), puis l'interface se relance d'elle-même (PowerShell qui attend sa fermeture, `LMAGENT_SANS_NAVIGATEUR` : pas de nouvel onglet, la page ouverte se recharge) ; **nouvelle version annoncée** : `mise_a_jour.annoncer()` (lancé par `lmagent.interface`, puis toutes les 6 h) remplit `mise_a_jour.DISPONIBLE` sans rien installer (GitHub pour la version installée, `maj_code.nouveautes()` par git depuis le code), lu par `/api/mise_a_jour/etat` : bandeau en haut de chaque page (`annoncerMiseAJour` dans `app.js` : Installer maintenant, Télécharger l'installeur, Nouveautés, Plus tard = caché pour cette version) et encadré dans Paramètres ; les tests bloquent le vrai git (`sans_git` dans `conftest.py`) |
| `.github/workflows/tests.yml` | tests (Windows, Python 3.12, Node.js) sur le dépôt public à chaque envoi sur `main` / `local-simple` et sur les pull requests ; appelé d'abord par `publier.yml` (installeur fabriqué seulement s'ils passent) |
| `installeur/`, `.github/workflows/publier.yml` | `LMAgent.spec` (PyInstaller, sans console ; tous les fichiers `.py` du code sont trouvés tout seuls, sous-dossiers compris, par `installeur/modules_du_code.py`), `LMAgent.wxs` (WiX v5, installation par utilisateur) ; un tag `vX.Y.Z` sur le dépôt public publie l'installeur |
| `outils/` | `lancer_interface.bat`, `planifier.ps1` (tâches de l'agent), `generer_logo.py` (logo style MyCMS à partir de `outils/logo/`) |
| `src/alternance/relances.py`, `recherche.py`, `alternance/` | routines : suivi + relances, nouvelles candidatures, les deux ; mode `mails` (lecture de la messagerie seulement) |
| `src/alternance/reponses_lba/` | routine « Réponses La Bonne Alternance » : lettre et réponses manquantes de toutes les candidatures La Bonne Alternance |
| `src/alternance/postuler/` | assistant de candidature par formulaire en ligne de commande ; fonctions réutilisées par l'interface (`ecrire_lettre`, `reponses_de`, `lettres_des_brouillons`) |
| `src/alternance/maj_tableau/` | mise à jour interactive du tableau |
| `alternance/donnees/` | **données personnelles** (non versionnées) + modèles `*.example.*` versionnés : `config_alternance.json`, `profil.md`, `interdits.md` (contre-prompt), `suivi_alternance.xlsx`, `reponses_lba.json`, `entreprises_refusees.csv`, `mails_candidatures.json` (mails déjà lus par `suivi/ailleurs/`), `sites_cherches.json` (sites d'entreprise déjà fouillés) |
| `src/alternance/donnees/`, `commun/` | chemins des données (rangement des anciens fichiers) ; config, profil, contre-prompt, mode essai, signature, pièces jointes |
| `src/alternance/reglages/` | tous les réglages modifiables (défauts, aides) ; `src/web/reglages_web/` les affiche et les enregistre |
| `src/web/categories_reglages/`, `templates/parametres.html`, `static/parametres.js` | page Paramètres : menu à gauche (Mon profil, Signatures, Candidatures et relances, Recherche d'entreprises, Formulaire La Bonne Alternance, Messagerie, Modèle et tour, Interface et compte, Avancé), catégorie retenue dans l'adresse (`#messagerie`), recherche d'un réglage dans toutes les catégories ; chaque **section** de `reglages/` va dans une catégorie (titres inchangés), les réglages techniques listés dans `AVANCES` vont dans « Avancé » ; un nouveau réglage dans une section inconnue tombe dans « Avancé » (test : chaque réglage dans une seule catégorie) |
| `src/alternance/modele/` | appels au modèle ; `lire_json` tolère ses erreurs de JSON (virgule en trop…), sinon redemande une fois |
| `src/alternance/messagerie/`, `imap/` | choisit `outlook/` (COM) ou `imap/` selon `messagerie.type` — même interface ; `imap/` : `texte`, `objets`, `connexion` (reprise si le serveur coupe), `lecture`, `brouillons`, `etiquettes` (libellé Gmail « Adresse à trouver » : posé à la création, remis d'aplomb par la routine Relances ; catégorie Outlook équivalente dans `outlook/`) |
| `src/alternance/suivi/` | lecture de la messagerie (`lecture` : `mettre_a_jour`, `relancer=False` pour « Mails reçus », bilan ; **tes propres mails écartés des mails reçus** dès `Passage` : `mes_adresses()` de la messagerie — adresse IMAP, comptes d'Outlook — sinon une relance rangée dans la boîte de réception était rattachée par son contenu et classée comme une réponse) : envois et relances programmées (`envois`), non-remises et réponses (`reponses`), classement par le modèle (`classement`), brouillon de relance (`relance`), candidatures faites hors de LM Agent d'après leurs accusés / réponses (`ailleurs`, lecture des mails dans `ailleurs_lecture` : formats Indeed, HelloWork, LinkedIn, La Bonne Alternance, sinon le modèle) |
| `src/alternance/rapprochement/` | quelle candidature un mail reçu concerne : adresse, domaine, outil à son nom (`…@entreprise.on.crisp.email`), mot distinctif du nom dans une adresse perso, sinon preuves dans le contenu (domaine, téléphone, nom + code postal, ou nom complet dans l'**objet** d'un mail de candidature — `nom_dans_l_objet`, réponse d'un cabinet RH ; pas pour les plateformes lues par leur format ; le nom seul dans le corps ne prouve rien) si une seule candidature correspond |
| `src/alternance/candidatures/`, `sources/`, `sites/` | choix des entreprises (liste perso, alertes LinkedIn, API La Bonne Alternance), site (`sites/recherche`) et contact de l'entreprise (`sites/exploration`) ; sans adresse : brouillon adressé à « Entreprise (adresse à trouver) » `<a-trouver@….invalid>`, **une seule fois par nom** (un autre établissement sans adresse d'une entreprise déjà dans le tableau ou déjà retenue est sauté : même brouillon) ; **sites déjà fouillés gardés** par `src/alternance/sites_connus/` (`sites_cherches.json` des données, clé SIRET sinon nom + ville, réglage `la_bonne_alternance.jours_recherche_site`, 7 jours, 0 = jamais gardé, rien en essai) : les entreprises de réserve jamais retenues ne sont plus refouillées à chaque passage et ne comptent plus dans `recherches_site_max` |
| `src/alternance/formulaire_lba/`, `formulaire_lba_chrome/`, `src/web/formulaire_web/` | bouton « 🧾 Ouvrir le formulaire prérempli » (page À postuler, candidatures La Bonne Alternance) : données préparées (`formulaire_lba` : identité de la signature des formulaires, section de réglages « Formulaire La Bonne Alternance prérempli » : situation, début et durée du contrat, école, rythme, CV), puis « Candidature simplifiée » remplie par l'extension (Chrome habituel) ou par `formulaire_lba_chrome` (Chrome à part piloté, qui exécute `web/extension/remplir.js`) ; **Chrome absent** : la page demande le navigateur (`src/chrome/navigateurs/` : Edge, Brave, Vivaldi, Opera, Opera GX : extension LMAgent installée dans ce navigateur (réglage par défaut, fiche ouverte avec le jeton) ou pilotés comme Chrome avec un profil `navigateur_<clé>` ; navigateur par défaut lu dans le registre ; bouton « Installer » : page des extensions de ce navigateur ; Firefox et navigateur par défaut : page ouverte, lettre copiée) ; **jamais de clic sur l'envoi** (l'utilisateur relit et envoie) |
| `web/extension/`, `src/web/extension_lba/` | extension Chrome LMAgent (manifest V3) : remplit le formulaire La Bonne Alternance dans le **Chrome habituel** (réglage « Ouvrir le formulaire dans », par défaut). Sécurité à garder : aucune permission (ni cookies, ni onglets), script de page sur le seul site La Bonne Alternance, données remises **une fois** contre un jeton aléatoire valable 2 min passé dans l'adresse (`#lmagent=<port>.<jeton>`, effacé par l'extension), point d'entrée `/api/extension/<jeton>` réservé à l'origine de l'extension (identifiant fixe tiré de la clé du manifest) ; `remplir.js` est le seul code de remplissage, partagé avec le mode « Chrome à part » ; jamais de clic sur l'envoi. **Formulaire ouvert par l'utilisateur hors de LMAgent** (sans jeton) : `contenu.js` attend que le formulaire apparaisse (MutationObserver, une fois par formulaire), `service.js` envoie l'adresse donnée par Chrome (`envoyeur.url`) à `/api/extension_fiche` (origine de l'extension vérifiée, réglage `la_bonne_alternance.remplir_hors_lmagent`), `extension_lba.donnees_fiche` reconnaît la fiche par `formulaire_lba.cle_fiche` (SIRET / identifiant d'offre ; ambigu = inconnue) : lettre et réponses si connue, sinon identité, recherche et CV ; `lmagentRemplirFormulaire(d, true)` ne remplit que les champs vides ; ni messagerie ni modèle à ce moment-là. Dossier copié dans les données (`extension_chrome/`) pour un chemin stable ; bouton « Installer » de la page À postuler |
| `src/alternance/pays/` | sites d'entreprises en France seulement (extension, sinon code postal / ville / téléphone / SIRET dans les pages) ; réglage `sites.verifier_france` |
| `src/alternance/reponses/`, `refus/` | lettres et réponses des formulaires (réponses pour **toute** candidature La Bonne Alternance, spontanée comprise) ; liste des entreprises écartées (raison, site, décision) |
| `src/alternance/tableau/` | tableau Excel (`classeur` : `Suivi`, `mise_en_forme`), statuts et couleurs (`statuts`), doublons (`doublons`, `texte`) (même SIRET, domaine, ou nom **et** ville : plusieurs établissements du même nom permis), `PAGE_A_POSTULER` |
| `src/web/app/`, `src/web/`, `web/templates/` | interface : tableau de bord, Suivi (avec formulaire d'ajout), À postuler, Écartées, Routines, Tour, LinkedIn, Journal, Paramètres |
| `src/web/relations/`, `api_linkedin/` | page LinkedIn : relations travaillant dans une entreprise du tableau ; import de l'export (`Connections.csv` ou l'archive `.zip` de LinkedIn, 20 Mo au plus) et ajout d'une relation à la main, **fusionnés sans doublon** (même profil, ou même nom dans la même entreprise), fichier réécrit d'un seul coup, l'ancien gardé en `.bak` |
| `src/web/lettres/`, `redaction/` | cartes de la page À postuler (lettres, réponses, adresses à trouver) ; bouton « Écrire ce qui manque » (modèle puis déchargement) |
| `src/web/vers_lba/`, `src/alternance/lba_recherche/` | bouton « 🎓 Postuler par La Bonne Alternance » des « adresse à trouver » : fiche connue (venues de La Bonne Alternance), sinon (liste perso…) entreprise cherchée au clic par son SIRET (Notes), sinon son nom, parmi les recruteurs à 1 km de son adresse (Base Adresse Nationale), gardée seulement avec un `recipient_id` ; lien et activité notés ; lettre du brouillon gardée (`reponses_lba.json`), statut « À postuler (La Bonne Alternance) », brouillon à la corbeille, puis « Écrire ce qui manque » (réponses aux questions) |
| `src/web/export_a_trouver/`, `src/web/api/exporter_a_trouver.py` | encadré « 📭 N candidature(s) sans adresse » de la page À postuler : « 🤖 Exporter pour une IA » télécharge les candidatures « Brouillon (adresse à trouver) » (`GET /api/a_trouver/export?format=md|json|csv`, connexion exigée, lecture seule) : `CONSIGNES` pour l'IA (adresse réelle, jamais inventée ni devinée, bonne entreprise en France, lettre envoyée telle quelle si on le lui demande, tableau ligne / email / page / envoyé en retour), puis chaque entreprise (numéro de ligne, poste, adresse, SIRET et activité tirés de Notes, site, fiche La Bonne Alternance, lettre du brouillon lue comme la page) ; LMAgent n'envoie toujours rien, l'utilisateur clique « ✅ Envoyée » avec l'adresse utilisée |
| `src/web/ecartees/` | page « Écartées » : raison, site / Google, « Candidater quand même » (feuille « À contacter »), « Abandonner », « Remettre » ; candidatures faites retirées |
| `src/web/routines/`, `planification/` | page Routines (`routines.html`, `static/routines.js`) : lancement en haut, avancement (passage, étape, entreprise, chronomètre) et journal en pleine hauteur, programmation et derniers lancements (noms lisibles, `libelle_lancement`) à droite ; lancement d'une routine en arrière-plan, bouton « Annuler » (arbre de processus, puis modèle déchargé) ; routines quotidiennes via le Planificateur de tâches : une tâche par heure (`LMAgent_<routine>_<HHMM>`, `--fois N` dans la commande), plusieurs heures par routine ; les anciennes `LMAgent_<routine>` restent listées et supprimables ; seules les tâches au nom LMAgent peuvent être supprimées ; **fin de routine annoncée** sur toutes les pages (`suivreFinRoutine` dans `app.js`, toutes les 5 s, `/api/routine/resume` = `routines.resume()` : état léger sans journal) : notification du navigateur (`tag` commun, un seul message même avec plusieurs onglets) si la page n'est pas regardée (`pageRegardee` : onglet caché **ou** fenêtre pas au premier plan, `document.hasFocus()`), sinon message dans la page (rien sur la page Routines regardée) ; sans autorisation ou réglage coupé, message laissé dans la page ; routine vue en cours retenue pour l'onglet (`sessionStorage`) : fin annoncée même après un changement de page ; autorisation demandée au premier clic de la page et au clic sur Lancer / Programmer (`demanderNotifications`), réglage `interface.notifier_fin_routine` ; il faut un onglet LMAgent ouvert (l'extension n'a volontairement aucune permission) |
| `src/web/icone_tache/`, `veille_tour/` | icône près de l'horloge (pystray) : Ouvrir / Quitter LMAgent ; **quitté par l'utilisateur** (icône, bouton ⏻, Ctrl+C : `quitter(par_l_utilisateur=True)`), **question** « Mettre aussi la tour en veille ? » (bouton ⏻ : dans une fenêtre de l'appli Oui / Non, `demanderOuiNon` dans `app.js`, jamais le `confirm()` du navigateur, `/api/veille_tour` puis `/api/quitter` avec `veille` ; icône ou Ctrl+C : fenêtre Windows `veille_tour.demander`) ; seulement si oui, LM Studio est fermé sur la tour puis la tour est remise en veille (réglage `tour.veille_en_quittant` coupé : aucune question, lu dans config.json au moment de quitter ; chaque étape notée dans `veille_tour.ARRET`, affichée en direct par la page de fermeture via `/api/arret`) — jamais pour une fermeture de mise à jour automatique (`par_l_utilisateur=False` par défaut), ni pendant une routine, ni si la carte graphique de la tour est occupée, ni si elle est injoignable |
| `src/web/assistant/` | assistant de premier lancement (tour oui/non, messagerie, villes, profil, CV, import d'une installation existante, `perso/` compris) |
| `web/static/tri.js`, `filtres.js`, `groupes.js`, `postuler.js` | barre d'outils pleine largeur des pages À postuler et Écartées : tri, recherche, filtres et **regroupement** (« Regrouper par » ville / type / source / activité : groupes repliables, type et source en colonnes côte à côte (sinon un groupe de 60 cartes cache les suivants), ville et activité les uns sous les autres, groupes repliés retenus ; cartes trouvées par `querySelectorAll('.carte[data-entreprise]')`, groupes vides cachés par `majGroupes`) (testés par Node.js) ; boutons de la page À postuler dans `postuler.js` ; recherche et filtres **retenus** dans le navigateur pour chaque page (`retenirChamps`, Suivi compris : un rechargement ne les efface plus), bouton « Effacer les filtres » ; bouton « 🔄 Recharger » des trois pages (`recharger()` dans `app.js` : `?frais=1`, qui relit aussi les lettres de la page À postuler sans attendre la fin du cache) |
| `src/alternance/importation_suivi/`, `src/web/api/importer_suivi.py` | « 📥 Importer un tableau de suivi » (page Suivi, assistant) : format reconnu par le contenu (.xlsx / .xlsm, .ods, CSV ou texte quel que soit le séparateur, UTF-8 ou Windows, JSON ; .xls refusé avec la marche à suivre), en-tête cherché dans les premières lignes, colonnes reconnues par `SYNONYMES` (sans accents ni majuscules), statuts traduits (`statut_lmagent`), dates relues ; **rien n'est perdu** (colonne inconnue, statut ou date illisibles -> Notes) ; ajout sans doublon (`deja_contactee`). **Le fichier envoyé est copié tel quel** dans `imports/` des données avant toute lecture (jamais modifié : c'est à lui qu'on revient), le tableau actuel y est sauvegardé avant d'être réécrit (d'un seul coup) ; refusé pendant une routine |
| `src/web/fiche/` | bouton ✏️ de la page Suivi : fiche de l'entreprise modifiable (nom, poste, adresse / lieu, contacts, une ou plusieurs adresses mail séparées par « ; » — `mails.adresses()` les lit partout : envois, réponses, relance adressée à toutes, non-remise d'une seule notée dans Notes (« Adresse invalide », sans relance prévue, quand toutes reviennent) —, téléphone, lien, source, notes), `/api/suivi/fiche`, ligne vérifiée par son numéro et le nom actuel |
| `src/web/rapport/` | page Rapport (paquet découpé : une fonction par fichier) : `rapport.generer`, `periode`, `texte`, `disque(s)` à la racine du paquet ; `bilan/` (ce que dit le tableau sur la période : envois, réponses, taux, sources, relances à venir), `journal/` (journaux du jour `logs/AAAA-MM-JJ.log`, routines en essai non comptées), `ia/` (**rapport rédigé par le modèle local**, « pour moi » ou « pour l'école », en arrière-plan, état `rapport.ia.ETAT`, enregistré dans `rapports/rapport_AAAA-MM-JJ_HHMM[_ecole].md`), `consignes_ia/` (consignes des deux rapports, annexe de l'école écrite par le code), `contexte_ia/` (données données au modèle, listes plafonnées), `rendu/` (Markdown simple échappé d'abord), `api/` (blueprint `api_rapport` : `/api/rapport/rediger`, `/api/rapport/etat`) |
| `src/web/theme/` | thème de l'interface (réglage `interface.theme` : système par défaut, clair, sombre) : `data-theme` sur `<html>` de toutes les pages, sinon `style.css` suit le thème de Windows (`prefers-color-scheme`) ; appliqué tout de suite à l'enregistrement des Paramètres |
| `config.json` | réglages de l'agent et de la tour (non versionné, dans `perso/` ou AppData ; modèle `config.example.json`) |

## Fonctionnement en bref

- **Statuts** : « Brouillon », « Brouillon (adresse à trouver) », « À postuler (La Bonne Alternance) »,
  « À postuler (formulaire du site) », puis « Candidaté (mail) » (suivi et relances automatiques),
  « Candidaté (La Bonne Alternance / formulaire du site / LinkedIn / autre canal) » (réponses suivies, sans relance),
  « Relance en brouillon », « Relance programmée », « Relancé », réponses (« Demande de disponibilités » : l'entreprise demande quand tu es disponible, sans date fixée, plus de relance ; « Entretien », « Réponse positive »,
  « Refus », « Candidature transmise » : suivie sans relance, « Réponse à lire »)… Liste dans `tableau/statuts/` ; Excel la
  lit dans une feuille cachée « Statuts » (limite de 255 caractères d'une liste écrite en dur).
- **Candidature** : adresse mail trouvée (site en France) → brouillon de mail ; sinon formulaire La Bonne Alternance
  **seulement si** l'API donne un `recipient_id` (bouton « Postuler ») ; sinon formulaire de contact du site ; sinon
  « adresse à trouver ». Les candidatures par formulaire ne créent **pas** de brouillon : lettre et réponses dans
  `reponses_lba.json`.
- **Filtre d'activité** : candidatures spontanées limitées aux codes NAF informatiques (`naf_acceptes`) ; les
  entreprises écartées sont notées dans `entreprises_refusees.csv` et traitées dans la page Écartées.
- **Consignes du modèle** : profil (`profil.md`) au début, contre-prompt (`interdits.md`) à la fin, relu à chaque mail.
  Règle `reponses.NE_PAS_INVENTER` dans toute lettre et toute réponse : secteur, produits, clients seulement d'après les infos données (activité NAF notée « Activité : … » dans Notes et redonnée par `reponses.infos_du_tableau`), rien déduit du nom, nom jamais commenté (« m'inspire »…).
  La taille de l'entreprise n'est volontairement pas donnée au modèle.
- **Routines** (page Routines, planifiables) : Relances, Recherche, Les deux, Mails reçus (lecture seule de la
  messagerie, sans relance), Réponses La Bonne Alternance. Lancées par `lmagent --routine <nom> [--fois N]` dans un
  processus séparé ; plusieurs passages = une boucle qui relance des processus neufs (journal commun dans
  `logs/web_…`, écrit en temps réel, modèle gardé chargé entre les passages) ; annulables depuis la page.
- **Pièces jointes** : `commun.pieces_jointes()` ne renvoie que les fichiers qui existent ; un chemin cassé
  (config d'un autre PC) est cherché par son nom dans `pieces_jointes/`, sinon signalé dans le journal.
- **Messagerie** : dans les messages affichés, jamais « Outlook » en dur : `nom_messagerie()` (« ta messagerie » en IMAP). Outlook classique par COM (le nouvel Outlook n'a pas d'API ; Microsoft Graph refusé par le tenant
  de l'école) ou Gmail par IMAP (mot de passe d'application ; mails programmés trouvés avec `X-GM-RAW "in:scheduled"`,
  reconnexion automatique, lecture des brouillons en une requête sans les pièces jointes).
- **Version installée** : l'exe n'a pas de console (icône près de l'horloge) ; il se met à jour seul au démarrage
  et toutes les 6 h (fenêtre de progression de Windows), sauf si le réglage est coupé ; c'est la version installée
  qui installe la suivante, donc une correction de la mise à jour ne vaut qu'à partir de la version d'après.

## Où on en est (02/12/2026)

Dernière version publiée : **1.6.7** (historique dans `docs/CHANGELOG.md`). Depuis la 1.2 : interface refaite (tableau de bord, Paramètres par catégories, thème clair / sombre), rapport rédigé par le modèle (pour soi ou pour l'école), extension Chrome pour les formulaires La Bonne Alternance (autres navigateurs si Chrome est absent), routines suivies en direct et programmables à plusieurs heures, import d'un tableau de suivi tenu ailleurs, question avant de mettre la tour en veille en quittant, **tout `src/` en une fonction par fichier** (lancement : `python src`).

Fait et en service auparavant : installeur, mises à jour automatiques, icône, routines (dont Mails
reçus et Réponses La Bonne Alternance, annulables, planifiables), pages À postuler / Écartées (tri, recherche,
filtres, bouton « Écrire ce qui manque », formulaire La Bonne Alternance prérempli dans Chrome), formulaire d'ajout dans Suivi, sites en France seulement, réponses
rattachées même depuis un outil de support, une adresse perso ou d'après la signature, diagnostic de LM Studio sur
la tour, racine du dépôt rangée (`src/`, `outils/`, `docs/`, `perso/`), plus de terminal qui clignote pendant
une routine (`src/sans_fenetre/`), gros fichiers découpés en dossiers de petits modules (`agent`, `tour`, `imap`,
`sites`, `suivi`, `tableau`), ordre des machines tour → carte dédiée → NPU Intel (OpenVINO) → carte du processeur
→ processeur (mesuré sur un Core Ultra 5 125H : NPU ≈ 8 jetons/s, carte du processeur ≈ 8-12 jetons/s ; le NPU
laisse le PC utilisable).

Pistes ouvertes, non demandées :
- exceptions au filtre d'activité (éditeurs de logiciels déclarés comme commerces, réparation d'ordinateurs 95.11Z) ;
- mettre à jour le dépôt public (voir ci-dessous) après chaque série de changements, sur demande.

## Dépôt public

Une copie anonymisée existe sur un dépôt public (remote `public`), branches `main` et `local-simple`, **sans
historique privé** : chaque publication est un nouveau commit (`git commit-tree <branche>^{tree} -p public/<branche>`)
avec un message rédigé pour l'occasion. Ne publier **que sur demande**, après avoir vérifié les deux arborescences
(aucun nom, école, ville réelle, IP, nom de machine, identifiant ni secret, aucun nom d'entreprise ou de personne
tiré des données ; seuls les modèles `*.example.*` de `alternance/donnees/`). Une version se publie avec un tag
`vX.Y.Z` poussé sur `public` : le workflow fabrique l'installeur (vérifier ensuite sa taille, ~18 Mo).

**Historique des versions obligatoire** : à **chaque** nouvelle version (chaque tag `vX.Y.Z`), **avant** de publier,
regrouper les lignes de « À venir » (section vidée ensuite) en une ligne en haut de `docs/CHANGELOG.md` (dans la bonne série, `## 1.4 — …` ; nouvelle série si le deuxième chiffre
change) : `- **X.Y.Z** (JJ/MM/AAAA) — ce qui change pour l'utilisateur`, en une ou deux lignes, en français simple,
sans nom réel ni détail technique inutile. Committer ce changement sur `main` puis `local-simple` (même fichier sur les
deux branches) pour qu'il parte avec la version ; le message du commit public de la version reprend la même phrase.
