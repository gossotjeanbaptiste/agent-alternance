def _bases_des_serveurs():
    """Adresses des serveurs LM Studio réglés dans config.json (ce PC : ports 1234 et 1235), sans doublon."""
    import agent
    bases = []
    for s in agent.CONFIG.get("serveurs") or [{"url": "local"}]:
        url = str(s.get("url") or "")
        bases += ["http://localhost:1234", "http://localhost:1235"] if url == "local" else [url.removesuffix("/v1")]
    return list(dict.fromkeys(bases))
