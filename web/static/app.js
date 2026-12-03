const JETON = document.querySelector('meta[name="jeton"]').content;

async function poster(url, donnees) {
  const r = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Jeton": JETON },
    body: JSON.stringify(donnees || {}),
  });
  let json = {};
  try { json = await r.json(); } catch (e) { json = { ok: false, message: "Erreur " + r.status }; }
  if (r.status === 401 && json.connexion) {  // session expirée : retour à la page de connexion
    location.href = "/connexion?suite=" + encodeURIComponent(location.pathname);
  }
  return json;
}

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

// Question Oui / Non dans une fenêtre de l'appli (au lieu du confirm() du navigateur, « OK / Annuler »).
// Renvoie une promesse : true pour Oui ; Non, Échap ou clic à côté : false.
function demanderOuiNon(question, detail) {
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
    const actions = document.createElement("div");
    actions.className = "actions";
    const oui = document.createElement("button"), non = document.createElement("button");
    oui.className = "principal";
    oui.textContent = "Oui";
    non.textContent = "Non";
    actions.append(oui, non);
    d.appendChild(actions);
    let reponse = false;
    oui.addEventListener("click", () => { reponse = true; d.close(); });
    non.addEventListener("click", () => d.close());
    d.addEventListener("click", e => { if (e.target === d) d.close(); });     // clic à côté de la fenêtre
    d.addEventListener("close", () => { d.remove(); repondre(reponse); });
    document.body.appendChild(d);
    d.showModal();
    oui.focus();
  });
}

async function quitter() {
  let enCours = false;
  try { enCours = (await (await fetch("/api/routine")).json()).en_cours; } catch (e) {}
  if (!await demanderOuiNon("Arrêter l'interface ?", enCours
      ? "Une routine est en cours : elle continuera jusqu'au bout, mais tu ne verras plus son avancement ici." : "")) return;
  let veille = false;           // la tour n'est mise en veille que si on répond oui (réglage coupé : pas de question)
  if (!enCours) {
    try { if ((await (await fetch("/api/veille_tour")).json()).proposer)
      veille = await demanderOuiNon("Mettre aussi la tour en veille ?", "LM Studio y est fermé s'il a été ouvert " +
                                    "par LMAgent ; rien n'est fait si quelqu'un se sert de sa carte graphique."); } catch (e) {}
  }
  try { await poster("/api/quitter", { veille }); } catch (e) {}
  const afficher = (titre, texte) => {
    document.body.innerHTML = '<main><div class="carte" style="margin-top:40px; text-align:center">' +
      "<h1>" + titre + '</h1><p class="doux">' + texte + "</p></div></main>";
  };
  // Journal de la fermeture affiché en direct (LM Studio fermé sur la tour, mise en veille…), jusqu'à ce que
  // l'interface ne réponde plus. Une copie qui répond sans jamais finir : une autre interface tourne en parallèle.
  const echapper = s => String(s).replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  let lignes = [], repondEncore = true;
  const montrer = (titre, texte) => afficher(titre, (texte ? texte + "<br><br>" : "") +
    lignes.map(l => '<span style="display:block; text-align:left">' + echapper(l) + "</span>").join(""));
  afficher("Arrêt en cours…", "");
  for (let i = 0; i < 120; i++) {           // 90 s au plus
    await new Promise(r => setTimeout(r, 750));
    let etat;
    try { etat = await (await fetch("/api/arret", { cache: "no-store" })).json(); }
    catch (e) { repondEncore = false; break; }
    lignes = etat.lignes || [];
    montrer("Arrêt en cours…", "");
  }
  if (repondEncore) {
    afficher("L'interface répond encore",
      "Une autre copie de l'interface tourne sans doute en parallèle : quitte-la par son icône près de " +
      "l'horloge (ou Ctrl+C dans le terminal), puis relance LMAgent une seule fois.");
  } else {
    montrer("Interface arrêtée",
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

// Fin d'une routine : chaque page LMAgent suit la routine (toutes les 5 s) et annonce sa fin. Page regardée (onglet
// affiché ET fenêtre au premier plan) : message en bas de la page (rien sur la page Routines, qui le montre déjà).
// Sinon (onglet caché, autre fenêtre devant) : notification du navigateur (autorisation demandée au premier clic,
// réglage « Notification du navigateur à la fin d'une routine ») ; sans elle, message laissé dans la page.
// La routine vue en cours est retenue pour l'onglet (sessionStorage) : sa fin est annoncée même après un changement de page.
const FIN_ROUTINE = { avant: null, notifier: true, cle: "lmagent-routine-en-cours" };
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
function pageRegardee() {
  return !document.hidden && (typeof document.hasFocus !== "function" || document.hasFocus());
}
function messageFinRoutine(r, nom) {
  if (nom.endsWith("(programmée)")) return "Routine terminée : " + nom;   // code de sortie inconnu ici
  if (r.annulee) return "Routine annulée : " + nom;
  if (r.code !== null && r.code !== undefined && r.code !== 0) return "Routine terminée avec une erreur : " + nom;
  return "Routine terminée : " + nom;
}
function annoncerFinRoutine(r, nom, lancement) {
  const texte = messageFinRoutine(r, nom), surRoutines = location.pathname === "/routines";
  if (!pageRegardee() && r.notifier && "Notification" in window && Notification.permission === "granted") {
    try {
      // étiquette propre au lancement : une étiquette commune remplaçait en silence la notification restée dans le
      // centre de notifications de Windows (plus de bannière après la première) ; plusieurs onglets : une seule
      const n = new Notification("LMAgent", { body: texte, tag: "lmagent-fin-routine-" + (lancement || nom),
                                              icon: "/static/logo.png" });
      n.onclick = () => { window.focus(); n.close(); if (!surRoutines) location.href = "/routines"; };
      return;
    } catch (x) {}
  }
  if (!surRoutines) annoncer(texte, texte.includes("erreur"));   // vu en revenant sur la page
}
async function suivreFinRoutine() {
  let r = null;
  try {
    const rep = await fetch("/api/routine/resume", { cache: "no-store" });
    if (rep.ok) r = await rep.json();
  } catch (x) {}
  if (!r) { setTimeout(suivreFinRoutine, 15000); return; }   // page de connexion, interface fermée : on réessaie
  const avant = routineVue();
  FIN_ROUTINE.notifier = r.notifier !== false;
  noterRoutineVue(r.en_cours ? { nom: r.nom || "routine", numero: r.numero ?? null, lancement: r.lancement || null } : null);
  const suivante = avant && r.en_cours && avant.numero != null && r.numero != null && r.numero !== avant.numero;
  if (avant && !r.en_cours) annoncerFinRoutine(r, avant.nom, avant.lancement);
  else if (suivante)   // la suivante de la file a démarré aussitôt : son code ne dit rien de la précédente
    annoncerFinRoutine({ ...r, code: null, annulee: false }, avant.nom + " (« " + r.nom + " » démarre)", avant.lancement);
  setTimeout(suivreFinRoutine, 5000);
}
function demanderNotifications() {
  try {
    if ("Notification" in window && Notification.permission === "default") Notification.requestPermission();
  } catch (x) {}
}
window.addEventListener("load", suivreFinRoutine);
// le navigateur ne demande l'autorisation qu'après un clic : le premier clic de la page suffit (une routine
// programmée n'a pas de clic sur « Lancer »)
document.addEventListener("click", () => { if (FIN_ROUTINE.notifier) demanderNotifications(); }, { once: true });
