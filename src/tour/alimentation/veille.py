import tour
from tour import alimentation


def veille(log=alimentation._print):
    return tour._ssh_action(
        "Add-Type -AssemblyName System.Windows.Forms; "
        "[System.Windows.Forms.Application]::SetSuspendState('Suspend', $false, $false)",
        "Tour mise en veille", log)
