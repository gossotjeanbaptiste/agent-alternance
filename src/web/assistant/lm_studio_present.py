from pathlib import Path
import commun
import shutil


# --- état affiché ---------------------------------------------------------------------------------
def lm_studio_present():
    return Path(commun.agent.LMS).exists() or bool(shutil.which("lms"))
