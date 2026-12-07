// Extension LMAgent : seul endroit qui contacte LMAgent (http://127.0.0.1, sur ce PC), pour le compte de contenu.js.
// Il n'accepte que les messages de sa propre extension venant d'une page de La Bonne Alternance, avec un jeton au
// bon format ; aucun cookie n'est envoyé (credentials: "omit") et rien n'est gardé.
// Sur un autre site, rien ne tourne dans la page sauf si elle a été ouverte par LMAgent (#lmagent=<port>.<jeton>,
// jeton à usage unique) ou si tu cliques l'icône LMAgent : remplir_site.js y est alors injecté.
const SITE = "https://labonnealternance.apprentissage.beta.gouv.fr/";
const PORT_LMAGENT = 8765;   // port de l'interface de LMAgent (web/app.py)

// À l'installation et au démarrage de Chrome : signale à LMAgent que l'extension est là (aucune donnée échangée),
// pour que sa page À postuler affiche « installée ». Sans LMAgent ouvert, rien ne se passe.
const signaler = () => fetch(`http://127.0.0.1:${PORT_LMAGENT}/api/extension_presente`,
  { method: "POST", credentials: "omit", cache: "no-store", redirect: "error" }).catch(() => {});
chrome.runtime.onInstalled.addListener(signaler);
chrome.runtime.onStartup.addListener(signaler);

chrome.runtime.onMessage.addListener((m, envoyeur, repondre) => {
  if (envoyeur.id !== chrome.runtime.id || !String(envoyeur.url || "").startsWith(SITE)) return false;
  if (m && m.type === "fiche") {
    // formulaire ouvert hors de LMAgent : l'adresse de la fiche est celle que Chrome donne (envoyeur.url), pas le message
    fetch(`http://127.0.0.1:${PORT_LMAGENT}/api/extension_fiche`,
          { method: "POST", credentials: "omit", cache: "no-store", redirect: "error",
            headers: { "Content-Type": "application/json" }, body: JSON.stringify({ url: envoyeur.url }) })
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => repondre(d && d.ok ? d.donnees : null))
      .catch(() => repondre(null));
    return true;   // réponse asynchrone
  }
  if (!m || !Number.isInteger(m.port) || m.port < 1024 || m.port > 65535
      || !/^[A-Za-z0-9_-]{40,64}$/.test(String(m.jeton || ""))) return false;
  fetch(`http://127.0.0.1:${m.port}/api/extension/${m.jeton}`,
        { method: "POST", credentials: "omit", cache: "no-store", redirect: "error" })
    .then((r) => (r.ok ? r.json() : null))
    .then((d) => repondre(d && d.ok ? d.donnees : null))
    .catch(() => repondre(null));
  return true;   // réponse asynchrone
});

// Formulaire du site d'une entreprise : remplir_site.js injecté dans l'onglet, après avoir attendu (10 s au plus) que la
// page affiche un champ (formulaires construits par JavaScript) ; le jeton est retiré de l'adresse.
async function remplirOnglet(tabId, donnees) {
  await chrome.scripting.executeScript({ target: { tabId }, files: ["remplir_site.js"] });
  await chrome.scripting.executeScript({ target: { tabId }, args: [donnees], func: async (d) => {
    if (/^#lmagent=/.test(location.hash)) history.replaceState(history.state, "", location.pathname + location.search);
    for (let i = 0; i < 20 && !document.querySelector("input:not([type=hidden]), textarea"); i++) {
      await new Promise((r) => setTimeout(r, 500));
    }
    return globalThis.lmagentRemplirSite(d);
  } });
}
const donneesDe = (url, options) => fetch(url, { method: "POST", credentials: "omit", cache: "no-store",
  redirect: "error", ...options }).then((r) => (r.ok ? r.json() : null)).then((d) => (d && d.ok ? d.donnees : null))
  .catch(() => null);

// Icône cliquée : l'adresse est celle que Chrome donne pour l'onglet (tab.url).
chrome.action.onClicked.addListener(async (tab) => {
  if (!/^https?:/.test(tab.url || "") || String(tab.url).startsWith(SITE)) return;   // La Bonne Alternance : contenu.js
  remplirOnglet(tab.id, await donneesDe(`http://127.0.0.1:${PORT_LMAGENT}/api/extension_site`,
    { headers: { "Content-Type": "application/json" }, body: JSON.stringify({ url: tab.url }) }));
});

// Page ouverte par le bouton « 🧾 Ouvrir le formulaire prérempli » de LMAgent : jeton dans l'adresse, utilisé une fois.
const utilises = new Set();
chrome.tabs.onUpdated.addListener(async (tabId, info, tab) => {
  const m = /#lmagent=(\d{4,5})\.([A-Za-z0-9_-]{40,64})$/.exec(tab.url || "");
  if (info.status !== "complete" || !m || String(tab.url).startsWith(SITE) || utilises.has(m[2])) return;
  utilises.add(m[2]);
  remplirOnglet(tabId, await donneesDe(`http://127.0.0.1:${m[1]}/api/extension/${m[2]}`));
});
