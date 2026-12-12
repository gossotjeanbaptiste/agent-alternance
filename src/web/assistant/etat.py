from pathlib import Path
import commun
import emplacements
import assistant


def etat():
    cfg, ag = commun.CFG, assistant.config_agent()
    m = (cfg.get("messagerie") or {})
    lba = cfg.get("la_bonne_alternance") or {}
    tour = ag.get("tour") or {}
    profil = commun.donnees.chemin("profil.md")
    return {
        "lm_studio": assistant.lm_studio_present(),
        "ancienne": str(assistant.chercher_ancienne_installation() or ""),
        "depuis_le_code": emplacements.DEPUIS_LE_CODE,
        "utiliser_tour": commun.agent.utiliser_tour(ag),
        "modele": ag.get("modele_ce_pc") or ag.get("modele") or "",   # modèle qui tourne sur ce PC
        "tour_url": next((s.get("url") for s in ag.get("serveurs") or [] if s.get("url") != "local"), ""),
        "tour_mac": tour.get("mac", "") if tour.get("mac") != "AA:BB:CC:DD:EE:FF" else "",
        "tour_ssh": tour.get("ssh", "") if "nom-de-la-tour" not in tour.get("ssh", "") else "",
        "messagerie": m.get("type", "outlook"),
        "imap_adresse": (m.get("imap") or {}).get("adresse", ""),
        "imap_mdp_defini": bool((m.get("imap") or {}).get("mot_de_passe_app")),
        "jeton_defini": bool(lba.get("jeton_api")),
        "villes": "\n".join(v.get("nom", "") for v in lba.get("villes") or []),
        "rayon": lba.get("rayon_km", 25),
        "profil": profil.read_text(encoding="utf-8") if profil.exists() else "",
        "signature": cfg.get("signature_formulaire") or {},
        "domaines": "\n".join(cfg.get("domaines_ignores") or []),
        "cv": [Path(p).name for p in cfg.get("pieces_jointes") or []],
    }
