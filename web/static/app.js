const JETON = document.querySelector('meta[name="jeton"]').content;

// poster(), l'état « en cours » des boutons : web/static/actions.js (chargé avant ce fichier, et par l'assistant)

async function deconnecter() {
  await poster("/api/deconnexion");
  location.href = "/connexion";
}

function annoncer(texte, erreur) {
  const m = document.getElementById("message");
  m.textContent = texte;
  m.style.background = erreur ? "var(--erreur)" : "";
  m.classList.add("visible");
  clearTimeout(m._t);
  m._t = setTimeout(() => m.classList.remove("visible"), 3500);
}

async function changerStatut(ligne, entreprise, statut, postule, brouillon_a) {
  const r = await poster("/api/statut", { ligne, entreprise, statut, postule: !!postule, brouillon_a: brouillon_a || "" });
  annoncer(r.message || (r.ok ? "Enregistré." : "Erreur"), !r.ok);
  return r.ok;
}

// Fenêtres de l'appli (jamais confirm(), alert(), prompt() ni les notifications du navigateur).
// fenetre(question, detail, {oui, non, champ, autre, avertissement}) : promesse ; true pour le bouton principal, false
// pour l'autre, Échap ou un clic à côté ; avec champ (valeur de départ) : le texte saisi, ou null. non: null = un seul
// bouton ; autre : troisième bouton (entre les deux), qui répond "autre" ; avertissement : promesse d'un texte ajouté
// à la fenêtre déjà ouverte s'il arrive (vide : rien), pour ne pas la retarder.
function fenetre(question, detail, o = {}) {
  return new Promise(repondre => {
    const d = document.createElement("dialog");
    d.className = "oui-non";
    const q = document.createElement("p");
    q.className = "question";
    q.textContent = question;
    d.appendChild(q);
    if (detail) {
      const p = document.createElement("p");
      p.className = "doux";
      p.textContent = detail;
      d.appendChild(p);
    }
    let champ = null;
    if (o.champ !== undefined) {
      champ = document.createElement("input");
      champ.value = o.champ;
      champ.addEventListener("keydown", e => { if (e.key === "Enter") { e.preventDefault(); oui.click(); } });
      d.appendChild(champ);
    }
    const actions = document.createElement("div");
    actions.className = "actions";
    const oui = document.createElement("button");
    oui.className = "principal";
    oui.textContent = o.oui || "Oui";
    actions.appendChild(oui);
    let reponse = false;
    oui.addEventListener("click", () => { reponse = true; d.close(); });
    if (o.autre) {
      const autre = document.createElement("button");
      autre.textContent = o.autre;
      autre.addEventListener("click", () => { reponse = "autre"; d.close(); });
      actions.appendChild(autre);
    }
    if (o.non !== null) {
      const non = document.createElement("button");
      non.textContent = o.non || "Non";
      non.addEventListener("click", () => d.close());
      actions.appendChild(non);
    }
    d.appendChild(actions);
    if (o.avertissement) o.avertissement.then(t => {
      if (!t || !d.open) return;
      const p = document.createElement("p");
      p.className = "doux";
      p.textContent = "⚠️ " + t;
      d.insertBefore(p, actions);
    }, () => {});
    d.addEventListener("click", e => { if (e.target === d) d.close(); });     // clic à côté de la fenêtre
    // réponse tout de suite ; la fenêtre est retirée après sa sortie animée (style.css). Ses clics ne comptent plus pour
    // boutonDeLAction (fenêtre fermée) : c'est le bouton de la carte, cliqué avant la question, qui travaille.
    d.addEventListener("close", () => { repondre(champ ? (reponse ? champ.value : null) : reponse); setTimeout(() => d.remove(), 200); });
    document.body.appendChild(d);
    d.showModal();
    (champ || oui).focus();
  });
}
const demanderOuiNon = (question, detail) => fenetre(question, detail);
const informer = (question, detail) => fenetre(question, detail, { oui: "OK", non: null });
const demanderTexte = (question, detail, valeur = "") => fenetre(question, detail, { oui: "Valider", non: "Annuler", champ: valeur });

async function quitter() {
  let enCours = false;
  try { enCours = (await (await fetch("/api/routine")).json()).en_cours; } catch (e) {}
  if (!await demanderOuiNon("Arrêter l'interface ?", enCours
      ? "Une routine est en cours : elle continuera jusqu'au bout, mais tu ne verras plus son avancement ici." : "")) return;
  // question seulement si la tour est allumée (vérifié en ~1,4 s au plus ; réglage coupé : pas de question) ; une mise
  // à jour de Windows en attente sur la tour est ajoutée à la fenêtre déjà ouverte dès qu'elle est connue
  let choix = "";
  if (!enCours) {
    try {
      const v = await (await fetch("/api/veille_tour")).json();
      if (v.proposer) {
        const maj = fetch("/api/veille_tour/maj").then(r => r.json()).then(d => d.maj ? v.maj : "");
        const r = await fenetre("La tour est allumée : que faire ?", v.aide + " LM Studio y est fermé avant ; rien " +
          "n'est fait si quelqu'un se sert de sa carte graphique.",
          { oui: "😴 Mettre en veille", autre: "⏻ Éteindre", non: "Laisser allumée", avertissement: maj });
        choix = r === true ? "veille" : r === "autre" ? "eteindre" : "";
      }
    } catch (e) {}
  }
  try { await poster("/api/quitter", { choix }); } catch (e) {}
  // Page de fermeture construite une seule fois (sans cascade : rien ne se rejoue) ; ensuite seuls le titre, le texte
  // et les lignes du journal changent. Réécrire toute la page à chaque relevé rejouait l'entrée en cascade en boucle.
  document.body.innerHTML = '<main><div class="carte" style="margin-top:40px; text-align:center; animation:none">' +
    '<h1></h1><p class="doux"></p><div class="journal-arret" style="text-align:left"></div></div></main>';
  const [titre, texte, journal] = ["h1", "p", ".journal-arret"].map(s => document.querySelector("main .carte " + s));
  const afficher = (t, x = "") => { titre.textContent = t; texte.textContent = x; };
  // Journal de la fermeture affiché en direct (LM Studio fermé sur la tour, mise en veille…), jusqu'à ce que
  // l'interface ne réponde plus. Une copie qui répond sans jamais finir : une autre interface tourne en parallèle.
  let lignes = [], repondEncore = true;
  afficher("Arrêt en cours…");
  for (let i = 0; i < 120; i++) {           // 90 s au plus
    await new Promise(r => setTimeout(r, 750));
    let etat;
    try { etat = await (await fetch("/api/arret", { cache: "no-store" })).json(); }
    catch (e) { repondEncore = false; break; }
    lignes = etat.lignes || [];
    for (let k = journal.children.length; k < lignes.length; k++) {   // seulement les lignes nouvelles
      const l = document.createElement("span");
      l.style.display = "block"; l.textContent = lignes[k];
      journal.appendChild(l);
    }
  }
  if (repondEncore) {
    afficher("L'interface répond encore",
      "Une autre copie de l'interface tourne sans doute en parallèle : quitte-la par son icône près de " +
      "l'horloge (ou Ctrl+C dans le terminal), puis relance LMAgent une seule fois.");
  } else {
    afficher("Interface arrêtée",
      "Tu peux fermer cet onglet. Pour la relancer : raccourci LMAgent (menu Démarrer ou bureau).");
    if (!lignes.length) window.close();  // journal à lire : la page reste ouverte (sinon seulement si autorisé)
  }
}

async function copier(texte, quoi = "Lettre copiée") {
  try { await navigator.clipboard.writeText(texte); annoncer(quoi + " : colle-la avec Ctrl+V."); }
  catch (e) { annoncer("Copie impossible : sélectionne le texte à la main.", true); }
}

// bouton « 🔄 Recharger » (Suivi, À postuler, Écartées) : données relues tout de suite (À postuler : lettres relues
// dans la messagerie, sans attendre la fin du cache) ; recherche et filtres restent (retenus par filtres.js)
function recharger() {
  if (typeof rechargerPage === "function") { rechargerPage(); return; }   // À postuler : sans recharger la page
  if (typeof progression === "function") progression(true);
  location.href = location.pathname + "?frais=1";
}
if (new URLSearchParams(location.search).has("frais")) {
  history.replaceState(null, "", location.pathname);   // un F5 ensuite ne relit pas la messagerie pour rien
}

// Listes des barres d'outils : largeur réglée sur le choix affiché (« Plus anciennes d'abord » lisible en entier,
// sans élargir les autres pour rien). Recalculée à chaque changement, filtres remis au chargement compris.
function ajusterListe(sel) {
  const choix = sel.selectedOptions[0];
  if (!choix) return;
  const c = ajusterListe.c || (ajusterListe.c = document.createElement("canvas").getContext("2d"));
  const st = getComputedStyle(sel);
  c.font = st.fontWeight + " " + st.fontSize + " " + st.fontFamily;
  sel.style.width = Math.ceil(c.measureText(choix.textContent).width + 46) + "px";   // texte + marges + flèche
}
function ajusterListes() { document.querySelectorAll(".barre-outils select").forEach(ajusterListe); }
document.addEventListener("change", e => { if (e.target.matches && e.target.matches(".barre-outils select")) ajusterListe(e.target); });
document.addEventListener("input", e => { if (e.target.matches && e.target.matches(".barre-outils select")) ajusterListe(e.target); });
window.addEventListener("load", ajusterListes);

// Nouvelle version disponible (vérifiée en arrière-plan par l'interface) : bandeau en haut de chaque page, avec
// « Installer maintenant », « Télécharger l'installeur » et « Nouveautés » ; « Plus tard » le cache pour cette version.
// Le même encadré (sans « Plus tard ») apparaît dans Paramètres → Interface et compte.
function encadreMiseAJour(e, plusTard) {
  const div = document.createElement("div");
  div.className = "bandeau-maj";
  const titre = document.createElement("span");
  titre.className = "titre-maj";
  titre.textContent = e.installee ? "⬆️ Nouvelle version de LMAgent : " + e.version + " (tu as la " + e.actuelle + ")"
                                  : "⬆️ " + e.nouveautes + " nouveauté(s) disponible(s) (branche " + e.branche + ")";
  div.appendChild(titre);
  const bouton = (texte, action, principal) => {
    const b = document.createElement("button");
    b.textContent = texte;
    if (principal) b.className = "principal";
    b.addEventListener("click", () => action(b));
    div.appendChild(b);
  };
  bouton(e.installee ? "Installer maintenant" : "Mettre à jour maintenant", installerMiseAJour, true);
  if (e.msi) bouton("💾 Télécharger l'installeur", () => { location.href = e.msi; });
  if (e.page) bouton("📰 Nouveautés", () => window.open(e.page, "_blank", "noopener"));
  if (plusTard) bouton("Plus tard", () => {
    try { localStorage.setItem("maj-ignoree", plusTard); } catch (x) {}
    div.remove();
  });
  return div;
}
async function annoncerMiseAJour() {
  const main = document.querySelector("main"), cadre = document.getElementById("maj-dispo");
  let e;
  try {
    const r = await fetch("/api/mise_a_jour/etat", { cache: "no-store" });
    if (!r.ok) return;                                   // page de connexion : rien à annoncer
    e = await r.json();
  } catch (x) { return; }
  if (cadre) {
    cadre.textContent = !e.verifie ? "Recherche d'une nouvelle version en cours…"
      : e.erreur ? "Recherche d'une nouvelle version impossible pour l'instant." : e.disponible ? "" : "Tu as la dernière version.";
    if (e.disponible) cadre.appendChild(encadreMiseAJour(e, ""));
  }
  if (!e.disponible || !main || cadre) return;           // Paramètres : l'encadré suffit
  const cle = e.installee ? "v" + e.version : "git-" + e.nouveautes;
  try { if (localStorage.getItem("maj-ignoree") === cle) return; } catch (x) {}
  main.prepend(encadreMiseAJour(e, cle));
}
async function installerMiseAJour(bouton) {
  bouton.disabled = true;
  const r = await poster("/api/mise_a_jour", {});
  annoncer(r.message || "Erreur", !r.ok);
  if (!r.redemarrage) { bouton.disabled = false; return; }
  await new Promise(ok => setTimeout(ok, 4000));       // l'interface se ferme, s'installe, puis se relance
  for (let i = 0; i < 120; i++) {
    try { if ((await fetch(location.pathname, { cache: "no-store" })).ok) { location.reload(); return; } } catch (x) {}
    await new Promise(ok => setTimeout(ok, 1500));
  }
}
window.addEventListener("load", annoncerMiseAJour);

// Fin d'une routine : la notification Windows est envoyée par l'interface elle-même (routines.annoncer_fin, icône
// près de l'horloge : centre de notifications, sans autorisation du navigateur). Chaque page LMAgent suit aussi la
// routine (toutes les 5 s) et met un message en bas de page à sa fin (rien sur la page Routines, qui le montre déjà).
// La routine vue en cours est retenue pour l'onglet (sessionStorage) : sa fin est annoncée même après un changement de page.
const FIN_ROUTINE = { avant: null, cle: "lmagent-routine-en-cours" };
// routine vue en cours : { nom, numero, lancement } (numero : lancement n°, change quand la suivante de la file
// démarre ; lancement : heure de début, étiquette de sa notification)
function routineVue() {
  let v = FIN_ROUTINE.avant;
  try { v = sessionStorage.getItem(FIN_ROUTINE.cle); } catch (x) {}
  if (!v) return null;
  try { const o = JSON.parse(v); if (o && o.nom) return o; } catch (x) {}
  return { nom: v, numero: null };      // (ancienne forme : le nom seul)
}
function noterRoutineVue(vue) {
  const v = vue ? JSON.stringify(vue) : null;
  FIN_ROUTINE.avant = v;
  try { if (v) sessionStorage.setItem(FIN_ROUTINE.cle, v); else sessionStorage.removeItem(FIN_ROUTINE.cle); } catch (x) {}
}
function messageFinRoutine(r, nom) {
  if (nom.endsWith("(programmée)")) return "Routine terminée : " + nom;   // code de sortie inconnu ici
  if (r.annulee) return "Routine annulée : " + nom;
  if (r.code !== null && r.code !== undefined && r.code !== 0) return "Routine terminée avec une erreur : " + nom;
  return "Routine terminée : " + nom;
}
function annoncerFinRoutine(r, nom) {
  const texte = messageFinRoutine(r, nom);
  if (location.pathname !== "/routines") annoncer(texte, texte.includes("erreur"));
}
async function suivreFinRoutine() {
  let r = null;
  try {
    const rep = await fetch("/api/routine/resume", { cache: "no-store" });
    if (rep.ok) r = await rep.json();
  } catch (x) {}
  if (!r) { setTimeout(suivreFinRoutine, 15000); return; }   // page de connexion, interface fermée : on réessaie
  const avant = routineVue();
  noterRoutineVue(r.en_cours ? { nom: r.nom || "routine", numero: r.numero ?? null, lancement: r.lancement || null } : null);
  const suivante = avant && r.en_cours && avant.numero != null && r.numero != null && r.numero !== avant.numero;
  if (avant && !r.en_cours) annoncerFinRoutine(r, avant.nom);
  else if (suivante)   // la suivante de la file a démarré aussitôt : son code ne dit rien de la précédente
    annoncerFinRoutine({ ...r, code: null, annulee: false }, avant.nom + " (« " + r.nom + " » démarre)");
  setTimeout(suivreFinRoutine, 5000);
}
window.addEventListener("load", suivreFinRoutine);
