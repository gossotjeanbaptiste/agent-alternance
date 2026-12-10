// Effets de l'interface (présentation seulement) : les chiffres clés (.chiffre, total des disques du Rapport) défilent
// jusqu'à leur valeur et les graphiques (tableau de bord, disques du Rapport) se dessinent quand ils apparaissent. Rien avec « mouvement réduit » :
// tout est affiché tel quel. Le texte final est toujours exactement celui donné par le serveur.
const GRAPHIQUES = ".hebdo, .empile, .ligne-canal, .disque";
// blocs qui entrent en cascade : même liste que dans style.css (« entrée des pages ») ; --i = rang dans l'ordre de la page
const ANIMES = "main > :not(dialog):not(script):not(.grille):not(.deux):not(.trois):not(.routines-grille):not(.parametres):not(.liste-cartes), .grille > .carte, .deux > .carte, .trois > .carte, .routines-grille > *, .parametres > *, .liste-cartes > .carte:nth-child(-n+12), .contenu-groupe > .carte:nth-child(-n+6), tbody > tr:nth-child(-n+20)";
const RANG_MAX = 14;   // au-delà, les blocs arrivent ensemble : la cascade ne dure jamais plus de ~0,6 s
const DUREE_CHIFFRE = 900;   // ms
const DUREE_DISQUE = 500;    // ms : balayage complet d'un disque du Rapport (le total au centre défile pendant ce temps)
const ENTREE_VISIBLE = 0.3;  // part de l'entrée de la carte après laquelle le disque démarre (carte déjà bien visible)

// "32 %" -> {avant: "", n: 32, dec: 0, sep: ".", apres: " %"} ; null si le texte n'est pas un nombre seul
function lireChiffre(texte) {
  const m = /^(\D*?)(\d+(?:[.,]\d+)?)(\D*)$/.exec((texte || "").trim());
  if (!m) return null;
  return { avant: m[1], n: parseFloat(m[2].replace(",", ".")), dec: (m[2].split(/[.,]/)[1] || "").length,
           sep: m[2].includes(",") ? "," : ".", apres: m[3] };
}

function ecrireChiffre(c, v) {
  return c.avant + v.toFixed(c.dec).replace(".", c.sep) + c.apres;
}

function defiler(el, attente, duree = DUREE_CHIFFRE, puissance = 4) {
  const cible = el.querySelector("a") || el;   // « à postuler », « relances » : le lien reste un lien
  const texte = el.dataset.valeur || cible.textContent, c = lireChiffre(texte);
  if (!c || c.n === 0) return;
  cible.textContent = ecrireChiffre(c, 0);
  setTimeout(() => {
    const debut = performance.now();
    const pas = t => {
      const p = Math.min(1, (t - debut) / duree), e = 1 - Math.pow(1 - p, puissance);   // décélération nette
      // entier arrondi vers le bas : la valeur finale n'apparaît qu'à la fin (même fin que le tracé d'un disque)
      cible.textContent = p < 1 ? ecrireChiffre(c, c.dec ? c.n * e : Math.floor(c.n * e)) : texte;
      if (p < 1) requestAnimationFrame(pas);
    };
    requestAnimationFrame(pas);
  }, attente);
}

// temps qui reste (ms) avant que l'entrée en cascade de la carte de el soit faite à la part donnée (0 si déjà passé)
function finEntree(el, part = 1) {
  const carte = el.closest(".carte"), a = carte && carte.getAnimations && carte.getAnimations().find(x => x.animationName === "entree-carte");
  if (!a || a.playState === "finished") return 0;
  const t = a.effect.getTiming();
  return Math.max(0, t.delay + t.duration * part - (a.currentTime || 0));
}

// Tracé d'une part (début d, longueur tracée l, fin de sa place = début de la suivante, sur 100) dans un balayage de duree ms qui ralentit sur le tour
// entier (ease-out cubique) : quand elle commence, combien de temps elle dure, et les images clés (stroke-dashoffset,
// px) qui suivent la même courbe — les parts restent tracées l'une après l'autre, sans saut de vitesse entre elles.
// tour : où finit le dernier trait (100 moins l'écart final) : c'est là que le balayage finit, à duree pile.
function etapesTrace(d, l, fin, duree, tour = 100, n = 8) {
  const courbe = x => 1 - Math.pow(1 - x, 3), inverse = p => 1 - Math.cbrt(1 - Math.min(1, p));
  const t0 = duree * inverse(d / tour), t1 = duree * inverse(fin / tour), images = [];   // l'écart entre deux parts compte dans le temps
  for (let i = 0; i <= n; i++) {
    const trace = Math.min(l, Math.max(0, tour * courbe((t0 + (t1 - t0) * i / n) / duree) - d));
    images.push({ offset: i / n, strokeDashoffset: (i === 0 ? l + 0.5 : l - trace) + "px" });
  }
  images[n].strokeDashoffset = "0px";
  return { delai: t0, duree: Math.max(1, t1 - t0), images };
}

function tracerDisque(disque, attente) {
  const parts = [...disque.querySelectorAll("circle[data-k]")], val = (c, v) => parseFloat(c.style.getPropertyValue(v));
  const der = parts[parts.length - 1], tour = val(der, "--d") + val(der, "--l");
  parts.forEach((c, k) => {
    const e = etapesTrace(val(c, "--d"), val(c, "--l"), k + 1 < parts.length ? val(parts[k + 1], "--d") : tour, DUREE_DISQUE, tour);
    c.animate(e.images, { duration: e.duree, delay: attente + e.delai, fill: "backwards" });
  });
}

function numeroter() {
  document.querySelectorAll(ANIMES).forEach((el, i) => el.style.setProperty("--i", Math.min(i, RANG_MAX)));
}

function lancerEffets() {
  numeroter();
  const reduit = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const graphiques = document.querySelectorAll(GRAPHIQUES), chiffres = document.querySelectorAll(".chiffre, .total-disque");
  if (reduit || !("IntersectionObserver" in window)) {
    graphiques.forEach(g => g.classList.add("visible"));
    return;
  }
  const vus = new IntersectionObserver(entrees => entrees.forEach(e => {
    if (!e.isIntersecting) return;
    vus.unobserve(e.target);
    if (e.target.matches(".total-disque")) defiler(e.target, finEntree(e.target, ENTREE_VISIBLE), DUREE_DISQUE, 3);   // même courbe et même fin que le balayage
    else if (e.target.matches(".chiffre")) {
      const carte = e.target.closest(".carte");   // démarre avec l'entrée de sa carte (délai de la cascade)
      defiler(e.target, carte ? parseFloat(getComputedStyle(carte).animationDelay) * 1000 + 120 : 0);
    } else {
      // disque : tracé quand sa carte est déjà bien visible (avant, il se jouait pendant qu'elle était transparente)
      if (e.target.matches(".disque")) {
        const attente = finEntree(e.target, ENTREE_VISIBLE);
        e.target.style.setProperty("--attente", attente + "ms");
        tracerDisque(e.target, attente);
      }
      e.target.classList.add("visible");
    }
  }), { threshold: 0.25 });
  graphiques.forEach(g => vus.observe(g));
  chiffres.forEach(c => {
    const r = c.getBoundingClientRect(), cible = c.querySelector("a") || c, ch = lireChiffre(cible.textContent);
    // déjà à l'écran : remis à 0 avant le premier affichage (sinon la vraie valeur clignote avant de défiler)
    if (ch && ch.n && r.top < innerHeight && r.bottom > 0) { c.dataset.valeur = cible.textContent; cible.textContent = ecrireChiffre(ch, 0); }
    vus.observe(c);
  });
}

// disques du Rapport : survol d'une part = sa ligne de légende surlignée, et inversement (aussi sans animation)
function relierDisques() {
  document.querySelectorAll(".disque").forEach(d => {
    const marquer = k => {
      d.classList.toggle("survol", k !== null);
      d.querySelectorAll("[data-k]").forEach(el => el.classList.toggle("actif", el.dataset.k === k));
    };
    d.addEventListener("pointerover", e => { const el = e.target.closest("[data-k]"); marquer(el ? el.dataset.k : null); });
    d.addEventListener("pointerleave", () => marquer(null));
  });
}

// barre de progression en haut : lancée au clic sur un lien vers une autre page de l'interface (pas un nouvel onglet,
// un téléchargement ni une ancre), retirée quand la page revient du cache du navigateur (retour arrière)
function progression(oui) {
  const barre = document.getElementById("progression");
  if (barre) barre.classList.toggle("charge", oui);
}

function lienInterne(e, a) {
  if (!a || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return false;
  if (a.target || a.hasAttribute("download") || a.origin !== location.origin || a.pathname.startsWith("/api/")) return false;
  return !(a.pathname === location.pathname && a.search === location.search);   // ancre de la même page
}

function suivreNavigation() {
  document.addEventListener("click", e => {
    if (lienInterne(e, e.target.closest && e.target.closest("a[href]"))) { progression(true); if (typeof noterOnglet === "function") noterOnglet(); }
  });
  window.addEventListener("pageshow", () => progression(false));
}

if (typeof module !== "undefined") module.exports = { lireChiffre, ecrireChiffre, lienInterne, etapesTrace };
else { lancerEffets(); suivreNavigation(); relierDisques(); }
