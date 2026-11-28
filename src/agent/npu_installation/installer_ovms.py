import shutil
import urllib.request
import zipfile
from agent import npu_installation


def installer_ovms(log):
    """OVMS téléchargé, vérifié (empreinte publiée à côté) et décompressé."""
    d = npu_installation.dossier()
    d.mkdir(parents=True, exist_ok=True)
    zip_ = d / "ovms.zip"
    log(f"   Téléchargement d'OpenVINO Model Server {npu_installation.VERSION_OVMS}...")
    with urllib.request.urlopen(npu_installation.URL_OVMS + ".sha256", timeout=60) as r:
        attendu = r.read().decode("ascii", "replace").split()[0].lower()
    if npu_installation._telecharger(npu_installation.URL_OVMS, zip_, log) != attendu:
        zip_.unlink(missing_ok=True)
        raise RuntimeError("empreinte d'OVMS différente de celle publiée : téléchargement abandonné")
    tmp = d / "ovms_tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    with zipfile.ZipFile(zip_) as z:
        z.extractall(tmp)
    shutil.rmtree(d / "ovms", ignore_errors=True)
    (tmp / "ovms").rename(d / "ovms")
    shutil.rmtree(tmp, ignore_errors=True)
    zip_.unlink(missing_ok=True)
