import agent


def chat(messages):
    c = agent.CONFIG
    req = {"model": c["modele"], "messages": messages, "tools": agent.TOOL_SCHEMAS, "temperature": 0.6}
    if not c.get("reflexion", False):
        req["reasoning_effort"] = "none"  # sans réflexion : environ 10x plus rapide
    return agent.post_chat(req)
