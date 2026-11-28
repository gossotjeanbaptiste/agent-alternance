import re
import urllib.request


def fetch_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "local-agent/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read(200_000).decode("utf-8", errors="replace")
    raw = re.sub(r"<(script|style)[\s\S]*?</\1>", "", raw)
    raw = re.sub(r"<[^>]+>", " ", raw)
    return re.sub(r"\s+", " ", raw)[:8000]
