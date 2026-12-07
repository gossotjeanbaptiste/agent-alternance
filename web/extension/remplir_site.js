// Formulaire de candidature ou de contact sur le site d'une entreprise : injecté par service.js SEULEMENT quand tu
// cliques l'icône LMAgent, quand la page a été ouverte par le bouton « 🧾 Ouvrir le formulaire prérempli » de la page
// À postuler (jeton dans l'adresse), ou par le Chrome piloté de LMAgent. Renvoie {ok, faits}. Ne remplit que les champs vides reconnus (nom, prénom,
// email, téléphone, objet, message, CV) ; ne touche ni aux cases à cocher (consentement), ni aux captchas.
// Ce code ne clique JAMAIS sur l'envoi : tu relis et tu envoies toi-même.
// shortcut: un formulaire dans un cadre (HubSpot, Typeform, Google Forms) n'est pas atteint : seule la page principale
// reçoit le script ; à revoir si ces formulaires sont fréquents (allFrames).
(() => {
  const annoncer = (texte, erreur) => {
    const boite = document.createElement("div");
    boite.textContent = texte;                       // texte seulement, jamais de HTML
    boite.setAttribute("role", "status");
    boite.style.cssText = "position:fixed;right:16px;bottom:16px;z-index:2147483647;max-width:420px;padding:12px 16px;"
      + "border-radius:10px;font:14px/1.4 system-ui,sans-serif;color:#fff;box-shadow:0 4px 16px rgba(0,0,0,.25);"
      + "background:" + (erreur ? "#b3261e" : "#1f4e78");
    const fermer = document.createElement("button");
    fermer.textContent = "✕";
    fermer.style.cssText = "margin-left:12px;background:none;border:0;color:#fff;cursor:pointer;font-size:14px";
    fermer.onclick = () => boite.remove();
    boite.appendChild(fermer);
    document.body.appendChild(boite);
    setTimeout(() => boite.remove(), 15000);
  };
  const saisir = (el, v) => {                        // comme une saisie au clavier (sites en React)
    const proto = el.tagName === "TEXTAREA" ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(proto, "value").set.call(el, v);
    ["input", "change", "blur"].forEach((t) => el.dispatchEvent(new Event(t, { bubbles: true })));
  };
  const visible = (el) => !el.disabled && !el.readOnly && el.getClientRects().length > 0;
  // tout ce qui décrit un champ, en minuscules : étiquette, autocomplete, nom, identifiant, texte d'aide
  const indice = (el) => [...(el.labels || [])].map((l) => l.innerText)
    .concat([el.getAttribute("aria-label"), el.autocomplete, el.name, el.id, el.placeholder])
    .join(" ").toLowerCase();
  // ordre important : prénom avant nom ; « nom de l'entreprise / société » n'est pas ton nom
  const REGLES = [
    ["complet", (el, t) => /nom (et|&) pr[ée]nom|pr[ée]nom (et|&) nom|nom complet|full.?name/.test(t)],
    ["email", (el, t) => el.type === "email" || /e-?mail|courriel/.test(t)],
    ["tel", (el, t) => el.type === "tel" || /t[ée]l[ée]phone|\btel\b|phone|mobile|portable/.test(t)],
    ["prenom", (el, t) => /pr[ée]nom|first.?name|given/.test(t)],
    ["societe", (el, t) => /entreprise|soci[ée]t[ée]|company|organi[sz]ation|ville|city|pays|country|user/.test(t)],
    ["nom", (el, t) => /\bnom\b|last.?name|family|surname/.test(t)],
    ["complet", (el, t) => /\bname\b|identit/.test(t)],
    ["objet", (el, t) => /objet|sujet|subject/.test(t)],
  ];

  globalThis.lmagentRemplirSite = (d) => {
    if (!d) {
      annoncer("LMAgent ne répond pas (fermé, ou lien déjà utilisé) : ouvre LMAgent, puis clique l'icône LMAgent.", true);
      return { ok: false, faits: [] };
    }
    const valeurs = { email: d.applicant_email, tel: d.applicant_phone, prenom: d.applicant_first_name,
      nom: d.applicant_last_name, complet: (d.applicant_first_name + " " + d.applicant_last_name).trim(),
      objet: "Candidature en alternance" };
    const faits = [];
    const libres = (sel) => [...document.querySelectorAll(sel)].filter((el) => visible(el) && !el.value);
    libres("input:not([type]), input[type=text], input[type=email], input[type=tel]").forEach((el) => {
      const t = indice(el);
      const regle = REGLES.find(([, test]) => test(el, t));
      if (regle && valeurs[regle[0]]) { saisir(el, valeurs[regle[0]]); faits.push(regle[0]); }
    });
    // le message : la zone de texte qui en parle, sinon la plus grande
    const zones = libres("textarea");
    const zone = zones.find((el) => /message|motivation|lettre|cover|comment|pr[ée]sentation/.test(indice(el)))
      || zones.sort((a, b) => b.clientHeight - a.clientHeight)[0];
    if (zone && d.applicant_message) { saisir(zone, d.applicant_message); faits.push("message"); }
    const fichiers = [...document.querySelectorAll("input[type=file]")].filter((el) => !el.disabled);
    if (d.cv && fichiers.length === 1 && !fichiers[0].files.length) {   // plusieurs champs fichier : on ne devine pas
      const octets = Uint8Array.from(atob(d.cv.contenu), (c) => c.charCodeAt(0));
      const dt = new DataTransfer();
      dt.items.add(new File([octets], d.cv.nom, { type: d.cv.type }));
      fichiers[0].files = dt.files;
      fichiers[0].dispatchEvent(new Event("change", { bubbles: true }));
      faits.push("cv");
    }
    if (!faits.length) {
      annoncer("LMAgent n'a trouvé aucun champ vide à remplir sur cette page (formulaire ailleurs, dans un cadre, "
        + "ou déjà rempli).", true);
      return { ok: false, faits };
    }
    annoncer("LMAgent a rempli " + faits.length + " champ(s)" + (faits.includes("cv") ? ", CV joint" : "")
      + (d.connue ? ", avec ta lettre pour cette entreprise." : (zone ? " (pas de lettre LMAgent pour ce site : "
        + "écris ton message)." : "."))
      + " Relis tout, coche ce qu'il faut, puis envoie toi-même.", false);
    return { ok: true, faits };
  };
})();
