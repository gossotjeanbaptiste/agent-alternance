<p align="center"><img src="web/static/logo.png" alt="LMAgent" width="160"></p>

# lm_agent

Agent IA local (LM Studio + Qwen3.5 9B) et routine automatique de recherche d'alternance :
candidatures et relances écrites par le modèle, déposées en **brouillon** dans **Outlook ou Gmail** (au choix),
suivi dans un tableau Excel, et une interface web locale pour tout piloter. Rien n'est jamais envoyé automatiquement.

**Première installation ?** Suis le [guide de démarrage](docs/GUIDE.md) : prérequis et configuration pas à pas.

1. [Installation](#1-installation)
2. [Utilisation](#2-utilisation)
3. [Réglages de l'agent : `config.json`](#3-réglages-de-lagent--configjson)
4. [Réglages de la routine : `config_alternance.json`](#4-réglages-de-la-routine--config_alternancejson)
5. [Ton profil et ce que tu ne veux pas dans tes mails](#5-ton-profil-et-ce-que-tu-ne-veux-pas-dans-tes-mails)
6. [Fonctionnement](#6-fonctionnement)
7. [Organisation du dépôt](#7-organisation-du-dépôt)
8. [Publier une version (installeur)](#8-publier-une-version-installeur)
9. [Ce qui n'est pas versionné](#9-ce-qui-nest-pas-versionné)

---

## 1. Installation

### Avec l'installeur (le plus simple)

1. Télécharge **`LMAgent-X.Y.Z.msi`** dans les *Releases* du dépôt et lance-le : installation pour ton compte,
   sans droits administrateur (Windows peut afficher « éditeur inconnu » : l'installeur n'est pas signé).
2. Ouvre **LMAgent** (menu Démarrer ou bureau) : crée ton compte, puis l'**assistant** te guide (deuxième PC pour
   l'IA ou non, messagerie, villes, profil, CV ; import possible d'une installation existante).
3. Installe **LM Studio** et le modèle `qwen/qwen3.5-9b` (sauf si l'IA tourne sur un deuxième PC).

Tes données vivent dans `%APPDATA%\LMAgent\` (config, tableau, profil, journaux…) : jamais touchées par les mises à
jour ni la désinstallation. Les **mises à jour s'installent toutes seules** au lancement (et toutes les 6 h), après
vérification de leur empreinte SHA-256 ; désactivable dans **Paramètres** → Interface et compte → Mises à jour.

### Depuis le code source

### Prérequis

- **Windows** et une messagerie au choix (voir [Messagerie : Outlook ou Gmail](#messagerie--outlook-ou-gmail)) :
  - **Outlook classique** avec ton compte configuré dedans (le nouvel Outlook ne se pilote pas par script, mais les brouillons y apparaissent aussi) ;
  - ou **Gmail** (ou toute messagerie IMAP) : aucun logiciel à installer.
- **Excel n'est pas nécessaire** : le script lit et écrit le `.xlsx` lui-même. Pour le consulter, LibreOffice Calc, Excel en ligne ou la page Suivi de l'interface suffisent (garde le format `.xlsx`).
- **Python 3** puis :
  ```bash
  pip install openpyxl pywin32 flask pillow
  ```
- **LM Studio** avec le modèle `qwen/qwen3.5-9b` (ou un autre, voir `modele`).
- Optionnel : une deuxième machine avec carte graphique (« la tour ») reliée par **Tailscale** — voir [docs/GUIDE_TOUR.md](docs/GUIDE_TOUR.md).

### Fichiers de configuration

Les fichiers réels contiennent des secrets et des données personnelles : ils **ne sont pas versionnés**.
Toutes tes données de la routine vivent dans **`alternance/donnees/`**, à côté de leurs modèles `*.example.*` :

```bash
mkdir perso
copy config.example.json perso\config.json
copy alternance\donnees\config_alternance.example.json alternance\donnees\config_alternance.json
copy alternance\donnees\profil.example.md alternance\donnees\profil.md
copy alternance\donnees\interdits.example.md alternance\donnees\interdits.md
copy alternance\donnees\suivi_alternance.example.xlsx alternance\donnees\suivi_alternance.xlsx
mkdir perso\pieces_jointes
```

Puis remplir chaque fichier (sections 3 à 5).

> Ancienne installation, avec ces fichiers directement dans `alternance/` : ils sont rangés tout seuls dans
> `alternance/donnees/` au premier lancement (et le chemin du tableau est corrigé dans la config).
> De même, `config.json`, `logs/`, `linkedin/`, `pieces_jointes/`… encore à la racine du projet sont rangés
> tout seuls dans **`perso/`** (rien n'est écrasé).

---

## 2. Utilisation

### Avec l'interface web (le plus simple)

Double-clique sur **`outils\lancer_interface.bat`**, ou dans PowerShell :
```bash
cd ~/Documents/lm_agent
python src
```
Le navigateur s'ouvre sur **http://127.0.0.1:8765**. Pour arrêter : bouton **⏻ Quitter** en haut à droite
(ou ferme la fenêtre noire). Après une mise à jour du code, quitte et relance l'interface.

**Premier lancement** : après la création du compte, un **assistant** pose quelques questions (deuxième PC pour l'IA
ou non, messagerie, villes et jeton La Bonne Alternance, profil et signature, CV) et peut importer une installation
existante ; il reste accessible depuis Paramètres.

**Connexion** : au premier lancement, l'interface te demande de créer un identifiant et un mot de passe
(8 caractères minimum) ; ensuite, il faut se connecter (case « Rester connecté 30 jours » possible).
Bouton **Se déconnecter** en haut à droite, mot de passe modifiable dans **Paramètres**.
Mot de passe oublié : supprime `alternance/donnees/acces_interface.json`, la page de création revient.

| Page | Ce qu'on y fait |
|---|---|
| **Tableau de bord** | indicateurs (envoyées, cette semaine, taux de réponse, entretiens, en attente, à postuler, relances en retard ou à faire d'ici 7 jours), candidatures envoyées par semaine (« Semaine 47 · 2026 »), où en sont les candidatures (étapes, détail des statuts au clic), envois par canal |
| **Suivi** | toutes les candidatures, filtres, changement de statut, fiche modifiable (plusieurs adresses mail possibles, séparées par « ; » : toutes servent au suivi des réponses et reçoivent les relances), **import d'un tableau tenu ailleurs** (Excel, LibreOffice, CSV, JSON… : colonnes reconnues d'après leur nom, le reste dans Notes, sans doublon ; le fichier d'origine est copié tel quel dans `imports/` des données et le tableau actuel y est sauvegardé ; aussi dans l'assistant de premier lancement) |
| **À postuler** | candidatures par formulaire (La Bonne Alternance, formulaire de contact du site) : ouvrir la page, copier la lettre et, pour La Bonne Alternance, les réponses aux trois questions (motivations, missions, expériences), puis « Envoyée ». « 🧾 Ouvrir le formulaire prérempli » remplit le formulaire La Bonne Alternance dans Chrome ; **sans Chrome**, la page demande quel navigateur utiliser (Edge, Brave, Vivaldi, Opera, Opera GX : prérempli, par l'extension LMAgent installée dans ce navigateur ; Firefox ou navigateur par défaut : page ouverte, lettre copiée). Avec l'extension, un formulaire « Candidature simplifiée » ouvert **toi-même** sur le site (fiche trouvée hors de LMAgent) est aussi prérempli : champs vides seulement, identité, recherche et CV, plus la lettre et les réponses si LMAgent connaît l'entreprise (LMAgent ouvert ; réglage « Préremplir aussi les formulaires ouverts hors de LMAgent »). Les candidatures « Formulaire du site » ont aussi « 🧾 Ouvrir le formulaire prérempli » (ton Chrome avec l'extension, ou la fenêtre Chrome de LMAgent selon le réglage) ; sur le **site d'une entreprise**, un clic sur l'icône de l'extension remplit les champs vides de son formulaire (identité, lettre si LMAgent en a une pour ce site, CV), jamais envoyé. Les candidatures **📧 par mail** y sont aussi : site de l'entreprise, recherche Google, « Envoyée » (statut « Candidaté (mail) », date d'envoi et relance prévue), « Abandonner » (brouillon mis à la corbeille), « 🔁 Régénérer un brouillon » si le brouillon est introuvable (lettre réécrite par le modèle, nouveau brouillon déposé, rien n'est envoyé) ; les candidatures **sans adresse** s'exportent d'un clic (« 🤖 Exporter pour une IA » : consignes, entreprises et lettres dans un fichier Markdown, aussi en JSON ou CSV) pour qu'une IA cherche les adresses, puis « 📥 Importer les adresses trouvées » relit le fichier qu'elle rend (CSV de l'export complété ou tableau Markdown : chaque adresse vérifiée, candidature passée en « Brouillon » et son brouillon réadressé à cette adresse dans ta messagerie — sinon par la routine Relances —, ou « Candidaté (mail) » si l'IA l'a envoyée) ; barre d'outils (recherche, filtres, tri) et cartes **regroupées par type de candidature** (Candidature La Bonne Alternance, par mail, formulaire entreprise, Adresse à trouver ; ou par ville), groupes repliables |
| **Écartées** | entreprises écartées par le filtre d'activité, « À examiner » et « Abandonnées », mêmes recherche, filtres, tri et regroupement par ville : « Candidater quand même », « Abandonner », « Remettre » |
| **Routines** | lancer « Relances » / « Recherche » / « Les deux » / « Mails reçus » / « Réponses La Bonne Alternance » (« essai » pour tester sans rien écrire ; « passages » pour l'enchaîner N fois d'affilée ; « mails depuis », par défaut le lundi de la semaine : ne relit que les mails à partir de ce jour) ; **avancement en direct** (passage, étape, entreprise en cours, chronomètre) et journal, aussi pour une routine **programmée** par le Planificateur (qui protège alors le tableau et peut être annulée) ; heures programmées et derniers lancements à droite ; **fin annoncée** quand tu es ailleurs : notification Windows (gardée dans le centre de notifications, même sans onglet LMAgent ouvert, sans autorisation à donner au navigateur), message en bas de page sur une autre page de LMAgent |
| **Tour** | état, réveil, LM Studio, mise en veille |
| **LinkedIn** | tes relations qui travaillent dans une entreprise du tableau ; **import de l'export LinkedIn** depuis la page (`Connections.csv` ou directement l'archive `.zip`, fusionné sans doublon) et ajout d'une relation à la main |
| **Rapport** | bilan chiffré d'une période, puis rapport rédigé par le modèle local **pour toi** (point d'étape, conseils) ou **pour l'école** (formel, avec en annexe la liste des entreprises contactées) ; « Imprimer / PDF » imprime le rapport seul |
| **Journal** | journal du jour en pleine page (ouvert sur la fin), autres jours au choix, filtre des lignes |
| **Paramètres** | menu de catégories à gauche (Mon profil, Signatures, Candidatures et relances, Recherche d'entreprises, Formulaire La Bonne Alternance, Messagerie, Modèle et tour, Interface et compte, Avancé) et recherche d'un réglage : profil, **ce que tu ne veux pas dans tes mails**, signatures (avec aperçu), mot de passe, et **tous les réglages** des deux configs (sections 3 et 4) avec une aide sous chaque champ |

Sécurité : l'interface n'écoute que sur 127.0.0.1 (aucun autre appareil ne peut s'y connecter), refuse les en-têtes Host
étrangers, exige d'être connecté (mot de passe haché, jamais stocké en clair ; attente croissante après 5 essais
ratés), et chaque action exige en plus un jeton secret renouvelé à chaque démarrage. Rien n'est chargé depuis Internet.

### En ligne de commande

| Commande | Rôle |
|---|---|
| `python src` | point d'entrée unique (= `LMAgent.exe` de la version installée ; `python lmagent.py` fait pareil) : interface ; `--routine relances|recherche|tout [--essai] [--fois N] [--depuis AAAA-MM-JJ]`, `--postuler`, `--maj-tableau`, `--agent` |
| `python src\alternance\relances.py` | suivi des réponses + relances en brouillon |
| `python src\alternance\recherche.py` | nouvelles candidatures |
| `python src\alternance\alternance` | les deux à la suite |
| `python src\alternance\postuler` | assistant de candidature par formulaire : ouvre la page, copie la lettre signée (touches 1 à 3 : réponses aux questions de La Bonne Alternance), met le tableau à jour |
| `python src\alternance\postuler --reponses` | écrit seulement les réponses aux questions qui manquent |
| `python src\alternance\maj_tableau` | met le tableau à jour d'après ta messagerie et te pose des questions (`--voir` = lecture seule) |
| `python src --agent` | agent en chat (fichiers, PowerShell, web) |
| `python src\tour etat / reveiller / veille / eteindre / redemarrer / annuler` | pilotage de la tour |

Ajoute `--essai` aux scripts de la routine pour tout simuler sans rien écrire.

### Tests

```bash
pip install pytest
python -m pytest
```
Plus de 500 tests (dossier `tests/`, un fichier par partie du code) : outils de mails, jours fériés, tableau,
rangement des données, réglages, sites des entreprises, La Bonne Alternance, orientation des candidatures,
suivi et relances, Gmail / IMAP (faux serveur), Outlook (sans le logiciel), assistant de candidature, interface web
(protection, pages, actions, réglages), outils de fichiers de l'agent, logo.
Ils ne touchent jamais à tes données (dossier temporaire via `LMAGENT_DONNEES`), n'accèdent pas au réseau,
n'utilisent ni le modèle, ni ta messagerie, ni la tour (tout est simulé).

### Tous les jours automatiquement

```bash
.\outils\planifier.ps1 -Tache relances -Heure 10:00
.\outils\planifier.ps1 -Tache recherche -Heure 10:15
```
`-Lister` affiche les tâches, `-Supprimer` en retire une, `-Maintenant` la lance tout de suite.
Plus simple : page **Routines** → « Tous les jours automatiquement » : une routine peut être programmée **à plusieurs heures**, chacune avec son **nombre de passages** (tâches `LMAgent_<routine>_<HHMM>`, ✕ pour en supprimer une ; marche aussi avec la version installée).
Le PC doit être allumé, session ouverte.

### Avant de lancer

- **Ferme le tableau Excel** (sinon le script enregistre une copie datée à côté).
- **Avec Outlook** : l'Outlook classique s'ouvre tout seul en arrière-plan, connecte-toi s'il le demande. **Avec Gmail** : rien à ouvrir.
- **La tour** : ta session Windows doit être ouverte (en veille ou verrouillée, c'est bon). Le script la réveille, ouvre LM Studio et Tailscale si besoin, puis libère tout à la fin.
- Les brouillons arrivent dans ta messagerie : **relis et envoie-les (ou planifie-les) toi-même**.

---

## 3. Réglages de l'agent : `config.json`

### À changer obligatoirement

| Clé | Quoi mettre |
|---|---|
| `utiliser_tour` | `true` si un deuxième PC (la tour) fait tourner l'IA ; `false` : seul ce PC est utilisé et tout ce qui concerne la tour est caché (absent : déduit de `serveurs`) |
| `serveurs` | Liste des serveurs LM Studio essayés dans l'ordre. **Sans tour** : ne garder que `{"nom": "ce PC", "url": "local"}`. **Avec tour** : remplacer `nom-de-la-tour` par son nom Tailscale (ex. `http://pc-tour:1236/v1`) |
| `tour.mac` | Adresse MAC de la carte **Ethernet** de la tour (`Get-NetAdapter` sur la tour) — pour le Wake-on-LAN |
| `tour.broadcast` | Adresse de diffusion du réseau local, en général `192.168.1.255` (ou `192.168.0.255`…) |
| `tour.ssh` | `utilisateur@nom-de-la-tour` (nom du profil Windows de la tour + nom Tailscale) |
| `tour.url_lmstudio` | Même adresse que la tour dans `serveurs` |
| `tour.wol_internet.hote` | Adresse publique de ta box, pour réveiller la tour depuis l'extérieur (laisser `""` sinon). La box doit avoir le Wake-on-LAN activé, sans filtre d'adresse source |

### Selon tes envies

| Clé | Défaut | Effet |
|---|---|---|
| `ordre_ce_pc` | `["carte_dediee", "npu", "carte_integree", "processeur"]` | Sur **ce PC**, dans l'ordre : carte graphique dédiée (NVIDIA, AMD RX, Intel Arc A/B — LM Studio en CUDA ou Vulkan), **NPU Intel** des Core Ultra (OpenVINO Model Server : la carte graphique reste libre, le PC reste utilisable pendant une routine), carte graphique du processeur (Vulkan), processeur seul. Ce qui manque sur le PC est sauté ; ce qui échoue passe la main au suivant ; retirer une ligne pour ne jamais l'utiliser |
| `modele_npu` / `npu_installation_auto` | `OpenVINO/Qwen3-8B-int4-cw-ov` / `true` | Modèle du NPU, et son installation la première fois qu'il sert (OVMS et le modèle, ~5 Go une seule fois, dans `%LOCALAPPDATA%\LMAgent\openvino`) |
| `gpu` | `"auto"` | Moteur LM Studio des cartes graphiques de ce PC : NVIDIA → CUDA le plus récent, AMD / Intel → Vulkan. Forcer avec `"cuda"` ou `"vulkan"` (mesuré sur un Core Ultra 5 125H, même lettre : carte du processeur / Vulkan ≈ 45-50 s, NPU / OpenVINO ≈ 40-60 s) |
| `modele` | `qwen/qwen3.5-9b` | Identifiant du modèle dans LM Studio |
| `contexte` | `16384` | Taille du contexte (doit tenir dans la mémoire de la carte graphique) |
| `reflexion` | `false` | `true` = le modèle « réfléchit » avant de répondre : ~10× plus lent |
| `decharger_a_la_fin` | `true` | Décharge le modèle à la fin pour libérer la VRAM |
| `fermer_lmstudio_apres` / `tour.fermer_lmstudio_apres` | `true` | LM Studio est ouvert au début s'il était fermé (sur ce PC / sur la tour), et refermé à la fin — seulement si c'est le script qui l'a ouvert |
| `tour.verifier_gpu` / `vram_libre_min_mo` / `gpu_utilisation_max` | `true` / `7000` / `40` | Avant d'utiliser la tour, lit sa carte graphique (nvidia-smi par SSH) : s'il reste moins de 7000 Mo libres ou qu'elle est utilisée à plus de 40 % (un jeu, par exemple), la tour est laissée tranquille et le travail se fait sur ce PC |
| `tour.veille_apres` | `false` | `true` = remet la tour en veille à la fin, seulement si elle dormait et que le script l'a réveillée. Désactivé par défaut : tu peux utiliser la tour en même temps |
| `tour.attente_reveil_s` | `150` | Temps max d'attente du réveil de la tour |
| `tour.wol_internet.ports` | `[9, 7]` | Ports UDP du Wake-on-LAN configurés dans la box |
| `tour.ssh_lan` | `""` | SSH de la tour par le réseau local (`utilisateur@192.168.1.XX`) : sert à relancer Tailscale sur la tour s'il est coupé |
| `tour.port_serveur` / `tour.lms_tour` | `1235` / chemin de `lms.exe` | Pour démarrer le serveur LM Studio de la tour par SSH s'il est arrêté |
| `dossiers_autorises` | `["~/Downloads"]` | Dossiers où l'agent a le droit de lire / écrire (en plus de `workspace/`) |
| `powershell_en_auto` | `false` | Autorise PowerShell dans les tâches automatiques (risqué) |
| `etapes_max` | `20` | Nombre max d'actions de l'agent par demande |

Les valeurs par défaut de la rubrique `tour` (dans `src/tour/config.py`) ne servent que si elle manque dans `config.json`.

---

## 4. Réglages de la routine : `config_alternance.json`

Fichier `alternance/donnees/config_alternance.json`. **Tout se règle aussi dans la page Paramètres** de l'interface
(liste complète, valeurs par défaut et aides dans `src/alternance/reglages/`) ; un réglage absent du fichier prend sa valeur par défaut.

Réglages plus fins, absents de la config d'exemple : longueur des relances et des réponses (`redaction.longueur_relance`,
`redaction.longueur_reponses`), intitulés et consignes des trois questions La Bonne Alternance (`redaction.questions`),
sites ignorés, mots des pages contact, pages essayées et pages lues par site (`sites.*`), messageries grand public et
débuts d'adresse génériques (`adresses.*`), chemins d'Outlook et délais (`outlook.*`), cache de la page À postuler et
passages max (`interface.*`).

### À changer obligatoirement

| Clé | Quoi mettre |
|---|---|
| `la_bonne_alternance.jeton_api` | Ton jeton API gratuit : créer un compte sur **api.apprentissage.beta.gouv.fr**. Vide = source ignorée |
| `la_bonne_alternance.villes` | Points de recherche `{"nom", "lat", "lon"}` (coordonnées sur geo.api.gouv.fr ou Google Maps) |
| `pieces_jointes` | Chemins de ton CV et de ton calendrier d'alternance (à mettre dans `perso/pieces_jointes/` depuis le code) |
| `tableau_suivi` | Chemin du tableau Excel ; vide = `suivi_alternance.xlsx` dans le dossier de données (créé automatiquement ; modèle : `suivi_alternance.example.xlsx`, 4 lignes fictives) |
| `signature_formulaire` | Ton nom, titre, téléphone, mail, LinkedIn, portfolio, GitHub : signature des lettres de formulaire (réglable aussi dans **Paramètres**) ; le nom sert aussi à l'objet par défaut d'une relance |
| `debut_signature` | 1re ligne de ta signature de mail (ex. `"Prénom NOM"`) : elle est retirée du mail d'origine relu avant d'écrire une relance |
| `domaines_ignores` | Domaines de ton école / employeur (ex. `["mon-ecole.fr"]`) : leurs mails ne sont jamais comptés comme des réponses d'entreprise |

### Selon tes envies

| Clé | Défaut | Effet |
|---|---|---|
| `mails_par_jour` | `5` | Nouvelles candidatures par lancement |
| `relance_apres_jours` | `8` | Délai avant une relance |
| `relances_max` | `2` | Relances max par entreprise |
| `relances_max_par_jour` | `5` | Plafond de relances par lancement |
| `heure_envoi_relance` / `fenetre_aleatoire_minutes` | `09:30` / `15` | Heure conseillée pour la relance (entre 9h30 et 9h44, prochain jour ouvrable) : affichée dans le journal et le tableau, à planifier toi-même (nouvel Outlook : Envoyer → Planifier l'envoi ; Gmail : flèche à côté d'Envoyer → Programmer l'envoi) |
| `jours_feries_alsace` | `false` | Ajoute le Vendredi saint et le 26 décembre |
| `messagerie.type` | `"outlook"` | `"outlook"` ou `"imap"` (Gmail…) : voir ci-dessous |
| `ajouter_signature` | `false` | `true` : ta signature est mise sous chaque brouillon (candidature et relance) : le fichier `signature_html` s'il est indiqué, sinon celle construite depuis `signature_formulaire`. Réglable aussi dans **Paramètres**. Laisse `false` si ta messagerie l'ajoute déjà (sinon elle apparaît deux fois) |
| `signature_html` | — | Avec `ajouter_signature` à `true` : chemin de ta signature Outlook (`%APPDATA%\Microsoft\Signatures\…htm`) |
| `reflexion` | `false` | Comme dans `config.json` |
| `la_bonne_alternance.codes_rome` | informatique | Métiers recherchés ([codes ROME](https://www.francetravail.fr)) |
| `la_bonne_alternance.rayon_km` | `25` | Rayon autour de chaque ville |
| `la_bonne_alternance.naf_acceptes` | informatique (62, 58.2, 26.x…) | Candidatures spontanées : seulement ces activités (codes NAF, un préfixe suffit). Écarte boutiques, bureautique, électricité, déchets… Les vraies offres ne sont pas filtrées. Les entreprises écartées sont listées à chaque passage dans `alternance/donnees/entreprises_refusees.csv` |
| `la_bonne_alternance.centre` | Lyon (exemple) | Ville de référence pour les poids |
| `la_bonne_alternance.villes_prioritaires` | Lyon, Villeurbanne (exemple) | Même poids que le centre (1), quelle que soit la distance |
| `la_bonne_alternance.demi_distance_km` / `poids_min` | `30` / `0.05` | Le poids des autres villes est divisé par 2 tous les 30 km depuis le centre (minimum 0,05). Les villes au poids fort sont interrogées en premier, plus souvent. Un `"poids"` écrit à la main sur une ville passe avant tout |
| `la_bonne_alternance.recherches_site_max` | `30` | Entreprises sans adresse dont le site est cherché et fouillé par passage (adresse mail, formulaire de contact) |
| `alertes_linkedin.expediteurs` / `jours` | LinkedIn / `3` | Lecture des alertes emploi LinkedIn reçues par mail |

### Messagerie : Outlook ou Gmail

Rubrique `messagerie`. Dans les deux cas, le script **n'envoie jamais rien** :
il lit tes mails (envois, réponses, avis de non-remise, alertes LinkedIn) et dépose des **brouillons**.

| | Outlook (`"type": "outlook"`, défaut) | Gmail / IMAP (`"type": "imap"`) |
|---|---|---|
| Logiciel nécessaire | Outlook classique (Windows) | aucun |
| Brouillons visibles dans | Outlook classique, nouvel Outlook, téléphone | Gmail (web, appli, téléphone) |
| Planifier un envoi | nouvel Outlook : Envoyer → Planifier l'envoi | Gmail : flèche à côté d'Envoyer → Programmer l'envoi |
| Relances | le mail d'origine est transféré | le mail d'origine est cité en dessous, avec ses pièces jointes |
| Signature | souvent ajoutée par Outlook lui-même : laisser `ajouter_signature: false` | Gmail n'ajoute pas sa signature aux brouillons créés par le script : mettre `ajouter_signature: true` (fichier HTML `imap.signature_html`, ou vide = signature construite depuis `signature_formulaire`) |
| Brouillons sans adresse | catégorie « Adresse à trouver » (orange) | libellé « Adresse à trouver » |

Les brouillons dont l'adresse reste à trouver portent cette étiquette (réglage `messagerie.etiquette_a_trouver`,
vide = aucune) ; elle est retirée à la routine Relances suivante une fois la vraie adresse mise dans le champ « À ».
Une adresse trouvée après coup (import des adresses trouvées, fiche ✏️) est mise **toute seule** dans le champ « À »
du brouillon : juste après l'import, sinon à la routine Relances suivante (Outlook : brouillon modifié ; Gmail :
brouillon remplacé par une copie identique avec la bonne adresse, l'ancien à la corbeille). Rien n'est envoyé.
Tous les autres brouillons sont prêts à partir (dans Gmail, la recherche `in:drafts -to:invalid` les liste).

**Mettre Gmail en place :**
1. Active la **validation en deux étapes** sur ton compte Google.
2. Crée un **mot de passe d'application** sur https://myaccount.google.com/apppasswords (nom : `lm_agent`) et copie les 16 lettres.
3. Dans `config_alternance.json` :
   ```json
   "messagerie": {
     "type": "imap",
     "imap": {"serveur": "imap.gmail.com", "port": 993, "adresse": "toi@gmail.com",
              "mot_de_passe_app": "abcd efgh ijkl mnop", "signature_html": ""}
   }
   ```
   Ce fichier n'est pas envoyé sur GitHub. Ne mets jamais ton mot de passe Google normal.
4. Teste sans rien écrire : `python src\alternance\relances.py --essai`.

Autres messageries IMAP : même principe avec leur serveur (Yahoo : `imap.mail.yahoo.com`, OVH, Orange, Free…).
Les comptes **Microsoft** (Outlook.com / Hotmail, et les comptes professionnels ou scolaires Microsoft 365)
refusent l'IMAP par mot de passe : garde Outlook pour eux.

Les relances que tu programmes dans Gmail sont reconnues (statut « Relance programmée »), puis « Relancé »
une fois parties. Avec une autre messagerie IMAP, qui ne montre pas les mails programmés, une relance qui quitte
les Brouillons sans être encore envoyée est supposée programmée ; si tu l'as supprimée, `python src\alternance\maj_tableau` corrige la ligne.

Si Office est installé ailleurs que d'habitude, indique le chemin d'`OUTLOOK.EXE` dans Paramètres → Avancé (`outlook.chemins_exe`).

---

## 5. Ton profil et ce que tu ne veux pas dans tes mails

**`alternance/donnees/profil.md`** guide l'écriture des mails : identité, formation, rythme, dates, postes visés, zone,
projets à mettre en avant, style souhaité, et **un exemple de mail qui te plaît** (le plus efficace
pour obtenir ton ton). Modèle : `profil.example.md`.

**`alternance/donnees/interdits.md`** est le « contre-prompt » : une interdiction par ligne (formules creuses, mots à bannir,
émojis…). Elles sont ajoutées **à la fin** de chaque consigne d'écriture (candidatures, relances, réponses aux questions
de La Bonne Alternance), là où le modèle les respecte le mieux. Fichier relu à chaque mail ; modifiable aussi depuis
la page **Paramètres**. Modèle : `interdits.example.md`.

---

## 6. Fonctionnement

- Le modèle tourne de préférence sur la tour : ce qui est éteint est rallumé (Tailscale, tour en veille,
  LM Studio et son serveur — ouvert dans ta session même verrouillée, puis refermé à la fin), puis chargement, travail,
  déchargement (remise en veille seulement si `veille_apres` est activé). Si elle ne répond pas, bascule sur le PC local.
  En quittant LMAgent, une question propose de la mettre en veille (réglage « Proposer de mettre la tour en veille… »).
- Rien n'est envoyé automatiquement : les candidatures et relances par mail arrivent en **brouillon** dans Outlook ou Gmail,
  à relire et envoyer. Les candidatures par formulaire (La Bonne Alternance, site de l'entreprise) ne créent pas de brouillon :
  leur lettre est gardée dans `alternance/donnees/reponses_lba.json` et affichée sur la page « À postuler ».
- Nouvelles entreprises, dans l'ordre : feuille « À contacter », alertes LinkedIn, La Bonne Alternance (offres et
  entreprises « susceptibles de recruter », gare par gare ; un `rayon_km` sur une ville remplace le rayon commun),
  puis l'**Annuaire des entreprises** de l'État (gratuit, sans clé) : toutes les entreprises actives des activités
  informatiques choisies, avec au moins un salarié, à moins de 60 km (≈ 1 h de route) de tes points de départ, même
  si elles ne cherchent pas d'alternant — les plus proches d'abord (Paramètres → Recherche d'entreprises →
  « Entreprises proches (annuaire) »).
- Entreprise sans adresse : son site est cherché (domaine évident type `nom.fr`, sinon recherche web), puis ses pages
  contact / recrutement sont lues pour trouver une adresse mail ou un formulaire de contact. Adresse trouvée → brouillon
  de mail ; sinon formulaire La Bonne Alternance (seulement si sa page a un bouton « Postuler », c'est-à-dire si
  l'API donne un destinataire `recipient_id` ; sinon ce n'est qu'une fiche), ou formulaire du site (statut « À postuler (formulaire du site) »).
  Le site et le formulaire trouvés sont notés dans la colonne Notes.
- Le tableau suit les envois, réponses, adresses invalides et relances ; `python src\alternance\maj_tableau` comble le reste.
- Réponses reçues par mail, classées par le modèle : « Entretien », « Réponse positive », « Refus »,
  « Candidature transmise » (« j'ai fait suivre aux RH / au service » : plus de relance, mais la réponse suivante
  est classée), « Réponse à lire » (le reste) ; un accusé de réception automatique ne change rien.
  Une réponse qui n'a pas pu être classée (modèle injoignable) est retentée au lancement suivant.
- **Candidatures faites ailleurs** (Indeed, HelloWork, LinkedIn, La Bonne Alternance, site d'une entreprise) :
  leurs accusés de réception et réponses reçus par mail complètent le tableau. Entreprise absente → nouvelle ligne
  « Candidaté (…) » (source = la plateforme), seulement si le poste est de l'informatique (réglage « Mots d'un poste
  en informatique » : écarte « Serveur H/F »…) ; « À postuler » → « Candidaté » à la date du mail ; refus, entretien…
  classés. Formats d'Indeed, HelloWork, LinkedIn et La Bonne Alternance lus directement, les autres par le modèle.
  Les mails lus sont notés dans `alternance/donnees/mails_candidatures.json` (une ligne supprimée n'est pas rajoutée).
  Désactivable dans Paramètres → Candidatures et relances → « Candidatures faites ailleurs ».
- Statuts d'une candidature envoyée, selon le canal : « Candidaté (mail) » (suivie et relancée automatiquement),
  « Candidaté (La Bonne Alternance) », « Candidaté (formulaire du site) », « Candidaté (LinkedIn) », « Candidaté (autre canal) ».
  Les anciens « Envoyé » et « Candidaté (hors mail) » sont convertis automatiquement (d'après les notes).
  La liste déroulante d'Excel lit ses statuts dans une feuille cachée « Statuts ».

---

## 7. Organisation du dépôt

```
lm_agent/
├── lmagent.py                 lanceur de 3 lignes (tâches planifiées, raccourcis) : fait comme python src
├── config.example.json        modèle de config.json (réglages de l'agent)
├── src/                       tout le code Python : un dossier par sujet, une fonction par fichier
│   ├── __main__.py, lmagent/  point d'entrée (python src) ; devient LMAgent.exe
│   ├── agent/, tour/, chrome/…   agent IA (LM Studio, journal), tour, Chrome, emplacements, mises à jour, version
│   ├── alternance/            la routine et ses modules ; à lancer : relances.py, recherche.py, alternance/,
│   │                          postuler/, maj_tableau/ (un dossier se lance par son nom : python src\alternance\postuler)
│   └── web/                   interface web (http://127.0.0.1:8765) : pages, actions, lecture du tableau…
├── alternance/donnees/        tes données (non versionnées) + leurs modèles *.example.*
├── web/                       templates/, static/ (HTML, style et JavaScript), extension/ (extension Chrome)
├── outils/                    lancer_interface.bat, planifier.ps1, génération du logo
├── installeur/                compilation de LMAgent.exe et de l'installeur .msi
├── docs/                      GUIDE.md (démarrage pas à pas), CHANGELOG.md (versions), GUIDE_TOUR.md (la tour)
├── tests/                     suite de tests (python -m pytest)
└── perso/                     tes fichiers quand l'appli est lancée depuis le code (non versionné) :
                               config.json, linkedin/, pieces_jointes/, logs/, workspace/, corbeille/, taches/
```

| Module (`src/alternance/` : chaque module est un dossier, avec un fichier par fonction) | Rôle |
|---|---|
| `commun/` | réglages partagés (config, profil, contre-prompt, mode essai) |
| `reglages/` | liste de tous les réglages modifiables (valeurs par défaut, aides) ; lue par le code et la page Paramètres |
| `donnees/` | emplacement des données personnelles (`alternance/donnees/`), rangement automatique des anciens fichiers |
| `jours/` | jours ouvrables, fériés, heure d'envoi des relances |
| `modele/` | appels au modèle IA |
| `mails/` | outils sur les adresses et le texte |
| `tableau/` | tableau de suivi Excel (colonnes, statuts, doublons) |
| `messagerie/` | choix de la messagerie (réglage `messagerie.type`) |
| `outlook/` | Outlook classique : lecture, brouillons, boîte d'envoi |
| `imap/` | Gmail / IMAP : lecture, brouillons déposés sur le serveur |
| `suivi/` | mise à jour du suivi et relances ; candidatures faites ailleurs (`ailleurs/`) |
| `sources/` | liste « À contacter », alertes LinkedIn, La Bonne Alternance |
| `annuaire/` | entreprises proches qui ne recrutent pas forcément (Annuaire des entreprises de l'État) |
| `candidatures/` | choix et rédaction des nouvelles candidatures |
| `sites/` | site des entreprises : le trouver, y chercher une adresse ou un formulaire de contact |
| `reponses/` | candidatures par formulaire : lettre et réponses aux questions |
| `refus/` | liste des entreprises écartées par le filtre d'activité |

Les modules de l'interface (`src/web/`) sont décrits dans l'en-tête de `src/web/app/__init__.py`.

---

## 8. Publier une version (installeur)

```bash
git tag v1.2.0
git push origin v1.2.0
```
Sur le dépôt public, GitHub Actions (`.github/workflows/publier.yml`) lance les tests, compile `LMAgent.exe`
(PyInstaller, `installeur/LMAgent.spec`), fabrique `LMAgent-1.2.0.msi` (WiX, `installeur/LMAgent.wxs`) et son
empreinte `.sha256`, puis crée la version GitHub : les installations existantes s'y mettent à jour seules.
Compilation locale de l'exe : `python -m PyInstaller installeur/LMAgent.spec --noconfirm` (dossier `dist/LMAgent/`).
Essai sans publier : onglet *Actions* → « Publier une version » → *Run workflow* (installeur en artefact).

## 9. Ce qui n'est pas versionné

Tout `perso/` (config.json, LinkedIn, CV, journaux…), tout `alternance/donnees/` sauf les modèles `*.example.*`
(config, profil, contre-prompt, tableau, lettres et réponses, liste des refus), CV / PDF — voir `.gitignore`.
La version installée garde tout dans `%APPDATA%\LMAgent\`.

## 10. Licence

LMAgent est distribué sous la **PolyForm Noncommercial License 1.0.0** (texte complet dans [`LICENSE.md`](LICENSE.md),
en anglais) : tu peux l'utiliser, le modifier et le partager gratuitement pour un usage **non commercial** (usage
personnel, recherche d'emploi ou d'alternance, école, association…), à condition de transmettre la licence et la ligne
« Required Notice » avec chaque copie. Tout usage commercial est interdit sans accord des auteurs.

Auteurs : **Jean-Baptiste GOSSOT**, qui a eu l'idée du projet et l'a lancé, et **Ethan WISS**.
