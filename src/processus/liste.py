import ctypes
from ctypes import wintypes
import processus


def liste():
    """[(pid, nom du programme)] lus par Windows, sans lancer de programme ; OSError si la liste est illisible."""
    k32 = ctypes.WinDLL("kernel32")   # instance à part : ses déclarations ne touchent pas ctypes.windll.kernel32
    snap = k32.CreateToolhelp32Snapshot
    snap.argtypes, snap.restype = [wintypes.DWORD, wintypes.DWORD], wintypes.HANDLE
    entree = ctypes.POINTER(processus.EntreeProcessus)
    for f in (k32.Process32FirstW, k32.Process32NextW):
        f.argtypes, f.restype = [wintypes.HANDLE, entree], wintypes.BOOL
    k32.CloseHandle.argtypes, k32.CloseHandle.restype = [wintypes.HANDLE], wintypes.BOOL
    instantane = snap(0x2, 0)   # TH32CS_SNAPPROCESS
    if instantane in (None, wintypes.HANDLE(-1).value):
        raise OSError("liste des processus illisible")
    try:
        e = processus.EntreeProcessus()
        e.dwSize = ctypes.sizeof(e)
        res = []
        ok = k32.Process32FirstW(instantane, ctypes.byref(e))
        while ok:
            res.append((e.th32ProcessID, e.szExeFile))
            ok = k32.Process32NextW(instantane, ctypes.byref(e))
        return res
    finally:
        k32.CloseHandle(instantane)
