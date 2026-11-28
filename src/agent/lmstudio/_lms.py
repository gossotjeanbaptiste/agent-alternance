import agent
import subprocess


def _lms(*args, timeout=600):
    exe = str(agent.LMS) if agent.LMS.exists() else "lms"
    return subprocess.run([exe, *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=timeout)
