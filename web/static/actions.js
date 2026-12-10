// Actions de l'interface : poster() (toutes les pages, assistant compris) et l'état « en cours » du bouton qui l'a
// lancée. Chargé avant app.js. Une seule implémentation pour tous les boutons, imports de fichiers compris.

// Derniers clics (en phase de capture) : élément cliqué et bouton qui le contient, s'il y en a un.
const CLICS = [];
document.addEventListener("click", e => {
  const b = e.target.closest ? e.target.closest("button") : null;
  CLICS.unshift({ n: e.target, b, t: Date.now() });
  CLICS.length = Math.min(CLICS.length, 4);
}, true);

function boutonDeLAction() {
  // le bouton du dernier clic, s'il date de moins de 1,5 s : un appel parti sans clic (minuterie, dépôt d'un fichier)
  // ne marque rien. Les clics dans une fenêtre déjà refermée ou retirée (« Oui », champ de saisie) sont passés : c'est le bouton
  // de la carte, cliqué avant la question, qui travaille.
  if (!CLICS.length || Date.now() - CLICS[0].t > 1500) return null;
  const c = CLICS.find(c => c.n.isConnected && !(c.n.closest && c.n.closest("dialog:not([open])")));
  return c ? c.b : null;
}

function marquerEnCours(b) {
  // désactivé + reflet qui le balaie (largeur inchangée) ; sa carte s'illumine si l'action dure ; renvoie la fin
  if (!b || b.classList.contains("en-cours")) return () => {};
  const avant = b.disabled, carte = b.closest(".carte");
  b.disabled = true; b.classList.add("en-cours"); b.setAttribute("aria-busy", "true");
  const lueur = carte && setTimeout(() => carte.classList.add("travaille"), 400);
  return ok => {
    clearTimeout(lueur);
    if (carte) carte.classList.remove("travaille");
    b.classList.remove("en-cours"); b.removeAttribute("aria-busy");
    if (!avant) b.disabled = false;
    if (!ok && b.isConnected) {          // erreur : courte secousse (le message reste celui de la page)
      b.classList.remove("refuse"); void b.offsetWidth; b.classList.add("refuse");
      setTimeout(() => b.classList.remove("refuse"), 400);
    }
  };
}

async function poster(url, donnees, element) {
  // donnees : objet (envoyé en JSON) ou FormData (fichier) ; element : ce qui montre l'état « en cours » quand il n'y a
  // pas de bouton cliqué (zone de dépôt d'un fichier), sinon le bouton de l'action
  const fin = marquerEnCours(element || boutonDeLAction());
  const fichier = donnees instanceof FormData, jeton = document.querySelector('meta[name="jeton"]').content;
  let json = {};
  try {
    const r = await fetch(url, {
      method: "POST",
      headers: fichier ? { "X-Jeton": jeton } : { "Content-Type": "application/json", "X-Jeton": jeton },
      body: fichier ? donnees : JSON.stringify(donnees || {}),
    });
    try { json = await r.json(); } catch (e) { json = { ok: false, message: "Erreur " + r.status }; }
    if (r.status === 401 && json.connexion) {  // session expirée : retour à la page de connexion
      location.href = "/connexion?suite=" + encodeURIComponent(location.pathname);
    }
  } catch (e) { fin(false); throw e; }
  fin(json.ok !== false);
  return json;
}
