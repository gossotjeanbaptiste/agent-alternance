from datetime import datetime
import agent


def log(msg: str):
    line = f"[{datetime.now():%H:%M:%S}] {msg}"
    with open(agent.LOGS / f"{datetime.now():%Y-%m-%d}.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")
