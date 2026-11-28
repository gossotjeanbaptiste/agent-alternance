import tour
from tour import diagnostic


def diagnostic_lmstudio():
    """Pourquoi LM Studio ne répond pas sur la tour (vérifications en lecture seule) : phrase pour le journal."""
    lms = diagnostic.T["lms_tour"].replace("'", "''")
    r = tour.ps_distant(f"""
$ProgressPreference = 'SilentlyContinue'
'SESSION=' + [string](Get-CimInstance Win32_ComputerSystem).UserName
'LMS=' + [string](Test-Path -LiteralPath '{lms}')
'BIONIC=' + [string][bool](Get-Process Bionic -ErrorAction SilentlyContinue)
'TACHE=' + [string](Get-ScheduledTaskInfo -TaskName '{tour.TACHE_LMSTUDIO}' -ErrorAction SilentlyContinue).LastTaskResult
$installee = (Test-Path "$env:LOCALAPPDATA\\Programs\\LM Studio\\LM Studio.exe") -or [bool](Get-ChildItem `
  HKCU:\\Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall, HKLM:\\Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall `
  -ErrorAction SilentlyContinue | Get-ItemProperty | ? {{ $_.DisplayName -match 'LM Studio' }})
'APPLI=' + [string]$installee
'EN_ATTENTE=' + [string](Get-ChildItem "$env:LOCALAPPDATA\\lm-studio-updater\\pending" -Filter *.exe -ErrorAction SilentlyContinue | Select-Object -First 1).FullName
""", timeout=30)
    return diagnostic.lire_diagnostic(r.stdout if r else None)
