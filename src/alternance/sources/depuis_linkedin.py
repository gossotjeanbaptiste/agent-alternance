import sources


def depuis_linkedin(ol):
    c = sources.CFG["alertes_linkedin"]
    if not c["actif"]:
        return []
    out = []
    for m in ol.recus(jours=c["jours"]):
        if not any(e in m["de"] for e in c["expediteurs"]):
            continue
        try:
            offres = sources.llm_json(
                "Voici un mail d'alerte emploi LinkedIn. Extrais les offres :\n"
                '[{"entreprise": "", "poste": "", "lieu": ""}]\n---\n' + m["corps"][:4000])
            for o in offres:
                if o.get("entreprise"):
                    out.append({**o, "contact": "", "email": "", "infos": "",
                                "lien": f"Alerte LinkedIn du {m['date']:%d/%m}", "source": "LinkedIn"})
        except Exception as e:
            sources.say(f"   ⚠️ alerte LinkedIn illisible ({e})")
    return out
