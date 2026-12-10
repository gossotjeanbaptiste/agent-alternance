// Encadré de l'onglet actif du menu. Écrit EN LIGNE dans la page, juste après <nav> (base.html l'inclut par Jinja ; d'où
// sa place avec les templates) : il s'exécute avant le premier affichage sans rien télécharger ni bloquer
// l'affichage. Testé par Node (tests/test_effets.py : departOnglet). Aucune accolade suivie de % ou # ici (Jinja).
// encadré de l'onglet actif : au clic, la place de l'ancien onglet est notée ; sur la nouvelle page, l'encadré (::before,
// sous le texte) part de là et glisse jusqu'au nouvel onglet en changeant de largeur. Le texte ne bouge jamais.
const ONGLET_AVANT = "onglet-avant";

function departOnglet(avant, apres) {
  // avant / apres = {x, w} (place à l'écran) -> transform de départ (origine à gauche), ou null s'il n'y a rien à faire
  if (!avant || !apres || !(avant.w > 0) || !(apres.w > 0)) return null;
  const dx = avant.x - apres.x, k = avant.w / apres.w;
  if (Math.abs(dx) < 1 && Math.abs(k - 1) < 0.01) return null;
  return "translateX(" + dx.toFixed(1) + "px) scaleX(" + k.toFixed(3) + ")";
}

function noterOnglet() {
  const a = document.querySelector("nav a.actif"), r = a && a.getBoundingClientRect();
  try { if (r) sessionStorage.setItem(ONGLET_AVANT, JSON.stringify({ x: r.left, w: r.width, t: Date.now() })); } catch (e) {}
}

function glisserOnglet() {
  let avant = null;
  try { avant = JSON.parse(sessionStorage.getItem(ONGLET_AVANT)); sessionStorage.removeItem(ONGLET_AVANT); } catch (e) {}
  const a = document.querySelector("nav a.actif");
  if (!a || !avant || Date.now() - avant.t > 10000 || !a.animate) return;   // retour arrière, vieux clic : pas d'animation
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const r = a.getBoundingClientRect(), depart = departOnglet(avant, { x: r.left, w: r.width });
  if (!depart) return;
  // créée en pause : l'encadré est à la place de l'ancien onglet dès la première image affichée, puis glisse quand la
  // page est vraiment affichée (pagereveal) ; sinon après deux images ; sécurité au bout d'une seconde
  const anim = a.animate([{ transform: depart, transformOrigin: "left" }, { transform: "none", transformOrigin: "left" }],
                         { duration: 350, easing: "cubic-bezier(0.23, 1, 0.32, 1)", pseudoElement: "::before", fill: "backwards" });
  anim.pause();
  const lancer = () => { if (anim.playState === "paused") anim.play(); };
  if ("onpagereveal" in window) addEventListener("pagereveal", lancer, { once: true });
  else requestAnimationFrame(() => requestAnimationFrame(lancer));
  setTimeout(lancer, 1000);
}

if (typeof module !== "undefined") module.exports = { departOnglet };
else glisserOnglet();
