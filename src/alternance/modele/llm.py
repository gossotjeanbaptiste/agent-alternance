import modele


def llm(prompt, system="Tu es un assistant qui aide un étudiant dans sa recherche d'alternance. Réponds en français.",
        temperature=0.7):
    req_body = {"model": modele.agent.CONFIG["modele"], "temperature": temperature, "messages": [
        {"role": "system", "content": system}, {"role": "user", "content": prompt}]}
    if not modele.CFG.get("reflexion", False):
        # Qwen3.5 « réfléchit » des milliers de mots avant chaque réponse : x10 sur le temps.
        req_body["reasoning_effort"] = "none"
    # passe par agent.post_chat : tour d'abord, bascule sur ce PC si elle lâche en cours de route
    return (modele.agent.post_chat(req_body).get("content") or "").strip()
