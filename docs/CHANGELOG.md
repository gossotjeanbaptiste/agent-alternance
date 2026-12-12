# Historique des versions

Une ligne par version publiée (la plus récente en haut) : ce qui a changé pour l'utilisateur.
Les mentions « tour » ne concernent que l'utilisation avec un deuxième PC (la tour).

## À venir (pas encore publié)

## 1.9 — une interface plus vivante

- **1.9.6** (12/12/2026) — Rapport rédigé par l'IA : il échouait sur 30 jours ou plus (trop de candidatures données
  au modèle) et l'ancien rapport réapparaissait ; il est de nouveau rédigé quelle que soit la période.
- **1.9.5** (12/12/2026) — FAQ : les réponses s'ouvrent et se referment en douceur.
- **1.9.4** (12/12/2026) — Nouvelle page « FAQ » ; au premier lancement, tu choisis ton modèle d'IA local (Qwen n'est
  plus imposé, avec une aide pour le choisir et l'ajouter) ; assistant plus lisible ; noms des auteurs dans la licence.
- **1.9.3** (11/12/2026) — LMAgent passe sous licence PolyForm Noncommercial 1.0.0 : libre pour un usage non commercial
  (fichier `LICENSE.md`, aussi installé avec le logiciel).
- **1.9.2** (11/12/2026) — Routines plus solides : si Outlook plante ou que la connexion à Gmail / IMAP coupe, la routine
  attend que la messagerie revienne, sinon s'arrête avec « Problème de messagerie détecté » et quoi faire ; le PC ne se met
  plus en veille pendant une routine ; (tour) réponse perdue pendant une veille du PC redemandée à la tour.
- **1.9.1** (10/12/2026) — (tour) En quittant, la question n'est posée que si la tour est allumée, avec trois choix : veille, extinction ou la laisser allumée (mise à jour de Windows en attente signalée) ; page Tour :
  bouton « Éteindre la tour » annulable et voyant « Session Windows ouverte » ; messages de la tour lisibles (accents corrigés).
- **1.9.0** (10/12/2026) — Interface plus vivante : fond lumineux (désactivable dans Paramètres), cartes en verre, pages qui entrent en cascade, onglet actif et catégories de Paramètres qui glissent, graphiques et disques du Rapport qui se dessinent, boutons et imports qui montrent qu'ils travaillent ;
  page À postuler plus rapide (cartes « squelettes », brouillons de l'Outlook classique relus en ~0,2 s) ; la page « Arrêt en cours… » ne se relance plus en boucle.

## 1.8 — un modèle par machine

- **1.8.5** (08/12/2026) — Recherche des entreprises proches : réglage « Départements cherchés » (ex. toute une région) à la place de la limite de distance ; un avis « Non remis » dû au transfert automatique raté chez le destinataire ne fait plus passer la candidature en « Adresse invalide ».
- **1.8.4** (08/12/2026) — Page À postuler beaucoup plus rapide avec Gmail (brouillons lus une seule fois, dès l'ouverture de LMAgent) ; quand une entreprise répond depuis une autre adresse (RH, recruteur), cette adresse est ajoutée à sa ligne du tableau (accusés de réception, « noreply » et filtres anti-spam comme Mailinblack ignorés).
- **1.8.3** (07/12/2026) — « 🧾 Ouvrir le formulaire prérempli » d'un formulaire du site s'ouvre dans ton Chrome habituel et l'extension le remplit, comme pour La Bonne Alternance (elle a désormais accès aux sites, mais n'agit que sur une page ouverte par LMAgent ou au clic sur son icône). Après la mise à jour : ↻ sous l'extension dans Chrome.
- **1.8.2** (07/12/2026) — Page À postuler : bouton « 🧾 Ouvrir le formulaire prérempli » aussi sur les candidatures « Formulaire du site » (fenêtre Chrome de LMAgent : identité, lettre, CV dans les champs vides) ; rien n'est envoyé.
- **1.8.1** (07/12/2026) — Extension Chrome : sur le site d'une entreprise, un clic sur l'icône LMAgent remplit les champs vides de son formulaire (identité, lettre si LMAgent en a une pour ce site, CV) ; rien n'est envoyé. Après la mise à jour : ↻ sous l'extension dans la page des extensions de Chrome, puis épingle son icône.
- **1.8.0** (06/12/2026) — Paramètres → Modèle et tour : champ « Modèle sur ce PC (quand la tour n'est pas là) »
  (tour) : un modèle plus léger sur ce PC que sur la tour, sans écrire de JSON dans « Avancé ».

## 1.7 — candidatures sans adresse confiées à une IA, relances soignées

- **1.7.9** (06/12/2026) — Un modèle par machine (réglage « Serveurs LM Studio », clé `modele`) : par exemple Gemma
  sur la tour et Qwen sur ce PC, y compris quand la tour lâche en pleine routine.
- **1.7.8** (04/12/2026) — Page À postuler plus rapide : elle s'affiche tout de suite, la messagerie (Outlook ou Gmail)
  est relue en arrière-plan ; après une routine ou avec « Recharger », les brouillons sont relus tout de suite.
- **1.7.7** (04/12/2026) — Fin de routine annoncée par une vraie notification Windows (centre de notifications,
  même sans onglet ouvert), plus aucune fenêtre du navigateur ; projets décrits en une phrase dans les lettres et relances, jamais cités par leur nom.
- **1.7.6** (03/12/2026) — Page Rapport : les graphiques « par canal » et « par source » ne laissent plus
  de grand vide ; les trois graphiques sont côte à côte, les relances à venir en dessous.
- **1.7.5** (03/12/2026) — Relances programmées dans Outlook : l'heure affichée est juste (une heure de trop
  avant) ; le Chrome piloté pour La Bonne Alternance ne peut plus être piloté par une page web ; attente après
  des échecs de connexion plafonnée.
- **1.7.4** (03/12/2026) — Une routine programmée attend la fin de celle en cours au lieu d'écraser le tableau ;
  un simple remerciement n'est plus pris pour une réponse positive (la relance reste prévue) ; réglages et compte
  enregistrés sans risque ; « Pixelo SAS » reconnu à l'import des adresses ; anciens journaux d'installation effacés.
- **1.7.3** (03/12/2026) — Recherche : le site d'un grand groupe ne prend plus plusieurs minutes à chercher ;
  les variantes de son nom, achetées et laissées sans site, faisaient attendre 24 s chacune.
- **1.7.2** (03/12/2026) — Recherche : aussi les entreprises d'informatique proches qui ne publient pas d'offre
  (Annuaire des entreprises de l'État), jusqu'à 60 km de tes points de départ, les plus proches d'abord ;
  rayon propre à une ville pour La Bonne Alternance.
- **1.7.1** (03/12/2026) — Page À postuler : bouton « 🔁 Régénérer un brouillon » quand le brouillon d'une
  candidature par mail est introuvable ; le modèle réécrit la lettre et un nouveau brouillon est déposé, sans rien envoyer.
- **1.7.0** (03/12/2026) — Relances (Outlook classique) : une seule signature ; Outlook mettait déjà la sienne dans
  le mail transféré, et LMAgent en ajoutait une deuxième.

## 1.6 — import d'un tableau de suivi, code réorganisé

- **1.6.9** (03/12/2026) — Le fichier des adresses trouvées par une IA est aussi reconnu par « Importer un tableau
  de suivi » (page Suivi) : ses adresses sont notées au lieu d'être ignorées ; notifications de fin de routine de
  nouveau affichées à chaque fois ; boutons d'import mieux espacés.
- **1.6.8** (03/12/2026) — Adresses trouvées par une IA : « 📥 Importer les adresses trouvées » (page À postuler)
  relit son fichier, vérifie et note chaque adresse, et réadresse tout seul le brouillon (Outlook ou Gmail, rien n'est
  envoyé) ; routines en file d'attente au lieu d'être refusées ; cartes regroupées par type de candidature ; une
  entreprise déjà contactée n'est plus reprise sous un autre établissement avec la même adresse.
- **1.6.7** (02/12/2026) — Page À postuler : bouton « 🤖 Exporter pour une IA » qui télécharge les candidatures sans
  adresse (consignes, entreprises et lettres) à donner à une IA qui cherche les adresses ; aussi en JSON et CSV.
- **1.6.6** (02/12/2026) — Routine en plusieurs passages plus rapide : le site d'une entreprise déjà fouillé n'est
  plus refouillé pendant 7 jours (réglable dans Paramètres → Avancé) ; entreprises écartées listées au premier
  passage seulement ; une seule candidature « adresse à trouver » par entreprise, même avec plusieurs établissements.
- **1.6.5** (02/12/2026) — Suivi des réponses fiabilisé : tes propres mails ne sont plus pris pour des réponses, une réponse d'un cabinet RH qui nomme l'entreprise est rattachée à sa candidature (plus de relance après une réponse) ;
  notification « Routine terminée » plus fiable (fenêtre en arrière-plan, changement de page) ; « ta messagerie » au lieu d'« Outlook » avec Gmail.
- **1.6.4** (01/12/2026) — Notification « Routine terminée » quand tu n'es pas sur la page Routines (autorisation
  demandée au premier lancement d'une routine, réglage dans Paramètres → Interface et compte).
- **1.6.3** (28/11/2026) — En quittant par ⏻, les questions s'affichent dans une fenêtre de LMAgent avec Oui / Non
  (plus la fenêtre « OK / Annuler » du navigateur).
- **1.6.2** (28/11/2026) — Nouvelle version annoncée en haut de chaque page (et dans Paramètres) : installer
  d'un clic, télécharger l'installeur ou lire les nouveautés ; « Plus tard » cache l'annonce jusqu'à la suivante.
- **1.6.1** (28/11/2026) — Page À postuler : regroupées par source, les candidatures s'affichent en colonnes côte à
  côte (le deuxième groupe n'est plus caché en bas de la page) ; guide et historique rangés dans `docs/`.
- **1.6.0** (28/11/2026) — Import d'un tableau de suivi tenu ailleurs (Excel, LibreOffice, CSV… : page Suivi et
  assistant ; le fichier d'origine est gardé intact) ; en quittant, la tour n'est mise en veille que si tu le
  confirmes ; note du canal corrigée dans l'assistant de candidature ; code réorganisé (depuis le code : python src).

## 1.5 — interface refaite

- **1.5.0** (27/11/2026) — Interface refaite : tableau de bord (semaines numérotées, étapes des candidatures),
  À postuler et Écartées regroupées par ville, routines suivies en direct (programmées comprises), rapport pour
  l'école imprimable, import LinkedIn depuis la page, Paramètres rangés par catégories, plusieurs adresses mail
  par candidature.

## 1.4 — rapport, navigateurs, routines planifiées

- **1.4.7** (27/11/2026) — Brouillons dont l'adresse reste à trouver étiquetés « Adresse à trouver » (libellé Gmail,
  catégorie Outlook, retirée une fois l'adresse renseignée) ; l'extension Chrome préremplit aussi les formulaires
  La Bonne Alternance ouverts hors de LMAgent (champs vides seulement, lettre et réponses si l'entreprise est connue).
- **1.4.6** (26/11/2026) — Routines programmées à plusieurs heures par jour, avec un nombre de passages par heure ;
  état des tâches sans accents cassés.
- **1.4.5** (26/11/2026) — Signature Outlook insérée sans casser les accents du mail.
- **1.4.4** (25/11/2026) — Rapport rédigé par le modèle : plus de consignes recopiées dans les titres, chiffres mieux distingués.
- **1.4.3** (25/11/2026) — Rapport de recherche rédigé par le modèle local (page Rapport).
- **1.4.2** (25/11/2026) — Nouveau statut « Demande de disponibilités » (reconnu dans les réponses, sans relance).
- **1.4.1** (25/11/2026) — Formulaire La Bonne Alternance sans Chrome : choix du navigateur (Edge, Brave, Vivaldi,
  Opera, Opera GX préremplis par l'extension ; Firefox : page ouverte, lettre copiée).
- **1.4.0** (25/11/2026) — Page Rapport : bilan des recherches sur une période (impression / PDF, texte à copier).

## 1.3 — réponses La Bonne Alternance, ordre des machines, confort de l'interface

- **1.3.9** (24/11/2026) — Statuts et filtres rangés par ordre alphabétique.
- **1.3.8** (24/11/2026) — Page Suivi : fiche de l'entreprise modifiable ; « Vérifier maintenant » met à jour le code par git.
- **1.3.7** (24/11/2026) — Thème de l'interface (système, clair ou sombre).
- **1.3.6** (24/11/2026) — Page Suivi : dernière réponse affichée en entier.
- **1.3.5** (20/11/2026) — Fermeture de LMAgent : LM Studio fermé sur la tour avant sa mise en veille, journal en direct.
- **1.3.4** (20/11/2026) — Quitter LMAgent remet la tour en veille (sauf mise à jour, routine en cours ou carte occupée).
- **1.3.3** (20/11/2026) — Filtres retenus d'un rechargement à l'autre, boutons Recharger / Effacer les filtres.
- **1.3.2** (20/11/2026) — « Postuler par La Bonne Alternance » aussi pour les adresses à trouver venues d'ailleurs.
- **1.3.1** (19/11/2026) — Ordre des machines : tour, carte graphique dédiée, NPU Intel, carte du processeur, processeur.
- **1.3.0** (19/11/2026) — Réponses négatives envoyées via La Bonne Alternance classées en refus d'après l'objet.

## 1.2 — formulaire prérempli, extension Chrome, candidatures faites ailleurs

- **1.2.9** (19/11/2026) — Tests automatiques sur GitHub avant chaque version.
- **1.2.8** (19/11/2026) — « Postuler par La Bonne Alternance » pour les adresses à trouver ; le modèle n'invente plus
  le secteur ni ne commente le nom des entreprises.
- **1.2.7** (19/11/2026) — Extension Chrome : installation guidée et état « installée ».
- **1.2.6** (19/11/2026) — Formulaire La Bonne Alternance prérempli par l'extension LMAgent dans le Chrome habituel ;
  « Ma recherche d'alternance » et CV choisis dans les paramètres.
- **1.2.5** (19/11/2026) — Bouton « Ouvrir le formulaire prérempli » (Chrome piloté).
- **1.2.4** (18/11/2026) — Candidatures faites ailleurs (Indeed, HelloWork, LinkedIn…) ajoutées d'après leurs mails ;
  option « mails depuis » ; messagerie injoignable : nouveaux essais puis message clair.
- **1.2.3** (17/11/2026) — Page Suivi pleine largeur ; dossier tour vide plus pris pour la tour.
- **1.2.2** (17/11/2026) — Plus de terminal qui clignote ; gros fichiers découpés en petits modules.
- **1.2.1** (17/11/2026) — Réponses rattachées même depuis un outil de support, une adresse perso ou la signature.
- **1.2.0** (17/11/2026) — Bouton Annuler des routines, routine « Mails reçus », statut « Candidature transmise ».

## 1.1 — pages À postuler et Écartées, réponses La Bonne Alternance

- **1.1.9** (16/11/2026) — Page Suivi : formulaire « Ajouter une candidature ».
- **1.1.8** (16/11/2026) — Routine « Réponses La Bonne Alternance ».
- **1.1.7** (16/11/2026) — Réponses aussi pour les candidatures spontanées ; bouton « Écrire ce qui manque ».
- **1.1.6** (16/11/2026) — Sites des entreprises : seulement en France.
- **1.1.5** (16/11/2026) — Brouillons sans adresse : le nom de l'entreprise dans le champ « À ».
- **1.1.4** (16/11/2026) — Recherche et filtres sur À postuler et Écartées.
- **1.1.3** (16/11/2026) — Page À postuler réparée (tri, « Envoyée », « Abandonner »).
- **1.1.2** (16/11/2026) — Tableau de bord : « à postuler » compté comme la page.
- **1.1.1** (16/11/2026) — À postuler : tri, adresses à trouver ; pièces jointes introuvables signalées.
- **1.1.0** (16/11/2026) — Journal des routines de nouveau en temps réel.

## 1.0 — version installée

- **1.0.9** (16/11/2026) — Routines : plus de plantage au premier emoji ; établissements du même nom acceptés.
- **1.0.8** (14/11/2026) — Page « Écartées » ; routines en plusieurs passages.
- **1.0.7** (13/11/2026) — Nom du compte et numéro de version visibles.
- **1.0.6** (13/11/2026) — Mises à jour : fenêtre de progression de Windows.
- **1.0.5** (13/11/2026) — Plus d'icône fantôme après Quitter.
- **1.0.4** (13/11/2026) — Mises à jour : l'installation se lance enfin.
- **1.0.3** (13/11/2026) — Icône près de l'horloge, exe sans console.
- **1.0.2** (13/11/2026) — Assistant : villes déjà connues reprises, saisie manuelle.
- **1.0.1** (13/11/2026) — Installeur : correction du .msi vide.
- **1.0.0** (13/11/2026) — Première version installée : installeur Windows, assistant de premier lancement, mises à jour automatiques.
