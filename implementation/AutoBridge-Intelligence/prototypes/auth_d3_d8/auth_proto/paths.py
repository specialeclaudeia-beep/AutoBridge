"""D6 (portée fichiers) et D7 (contrôle du fichier réellement ouvert)."""
from __future__ import annotations

import errno
import os
import re
import stat
import sys
from dataclasses import dataclass

from auth_proto.errors import Deny

_RESERVED = {"con", "prn", "aux", "nul", "conin$", "conout$", "clock$"} | {
    f"{base}{digit}" for base in ("com", "lpt") for digit in "123456789¹²³"
}
_DRIVE = re.compile(r"^[A-Za-z]:")
_FILE_ATTRIBUTE_REPARSE_POINT = 0x400


@dataclass(frozen=True)
class Target:
    final_path: str
    identity: tuple[int, ...] | None   # (volume, fichier) ; None en mode TEXT
    kind: str
    method: str


def lexical_check(raw: object, scope: str) -> str:
    """Refus par la forme du chemin, appliqué sur tous les systèmes (règle Windows conservatrice)."""
    if type(raw) is not str or not raw.strip():
        raise Deny("DENY_PATH_INVALID")
    if "\x00" in raw:
        raise Deny("DENY_PATH_INVALID")
    head = raw[:4].replace("/", "\\")
    if head.startswith("\\\\?\\") or head.startswith("\\\\.\\") or head.startswith("\\??\\"):
        raise Deny("DENY_PATH_DEVICE")
    if head.startswith("\\\\") and scope != "INCLUDE_NETWORK":
        raise Deny("DENY_PATH_NETWORK")
    rest = raw[2:] if _DRIVE.match(raw) else raw
    if ":" in rest:
        raise Deny("DENY_PATH_ALT_STREAM")
    for component in re.split(r"[\\/]", raw):
        stem = component.rstrip(" .").split(".")[0].rstrip(" ").casefold()
        if stem in _RESERVED:
            raise Deny("DENY_PATH_DEVICE")
    if raw.startswith("~"):
        raise Deny("DENY_PATH_NOT_ABSOLUTE")
    return raw


def _same_or_inside(child: str, parent: str) -> bool:
    child_n, parent_n = os.path.normcase(child), os.path.normcase(parent)
    try:
        return os.path.commonpath([child_n, parent_n]) == parent_n
    except ValueError:  # lecteurs différents sous Windows
        return False


# ---------------------------------------------------------------- Windows
def _windows_open(path: str, allow_reparse: bool, scope: str):  # pragma: no cover - Windows seulement
    import ctypes
    from ctypes import wintypes

    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.CreateFileW.restype = wintypes.HANDLE
    k32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                                wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    drive = os.path.splitdrive(path)[0]
    if drive and len(drive) == 2 and k32.GetDriveTypeW(drive + "\\") == 4 and scope != "INCLUDE_NETWORK":
        raise Deny("DENY_PATH_NETWORK")          # lecteur réseau mappé
    flags = 0x02000000 | 0x00200000              # BACKUP_SEMANTICS | OPEN_REPARSE_POINT
    handle = k32.CreateFileW(path, 0x80, 0x7, None, 3, flags, None)  # FILE_READ_ATTRIBUTES
    if handle == wintypes.HANDLE(-1).value:
        code = ctypes.get_last_error()
        raise Deny("DENY_PATH_NOT_FOUND" if code in (2, 3) else "DENY_PATH_UNREADABLE")
    try:
        class INFO(ctypes.Structure):
            _fields_ = [("attrs", wintypes.DWORD), ("c", wintypes.FILETIME), ("a", wintypes.FILETIME),
                        ("w", wintypes.FILETIME), ("volume", wintypes.DWORD), ("size_hi", wintypes.DWORD),
                        ("size_lo", wintypes.DWORD), ("links", wintypes.DWORD),
                        ("index_hi", wintypes.DWORD), ("index_lo", wintypes.DWORD)]
        info = INFO()
        if not k32.GetFileInformationByHandle(handle, ctypes.byref(info)):
            raise Deny("DENY_PATH_UNREADABLE")
        if info.attrs & _FILE_ATTRIBUTE_REPARSE_POINT and not allow_reparse:
            raise Deny("DENY_PATH_REPARSE_POINT")
        buffer = ctypes.create_unicode_buffer(32768)
        if not k32.GetFinalPathNameByHandleW(handle, buffer, 32768, 0):
            raise Deny("DENY_PATH_UNREADABLE")
        final = buffer.value
        if final.startswith("\\\\?\\UNC\\") and scope != "INCLUDE_NETWORK":
            raise Deny("DENY_PATH_NETWORK")
        if final.startswith("\\\\?\\"):
            final = final[4:]
        kind = "dir" if info.attrs & 0x10 else "file"
        return final, (info.volume, (info.index_hi << 32) | info.index_lo), kind, "WINDOWS_FINAL_PATH_BY_HANDLE"
    finally:
        k32.CloseHandle(handle)


# ------------------------------------------------------------------ POSIX
def _posix_final_path(fd: int, fallback: str) -> tuple[str, str]:
    proc = f"/proc/self/fd/{fd}"
    if os.path.exists(proc):
        return os.readlink(proc), "PROC_FD_READLINK"
    if sys.platform == "darwin":  # pragma: no cover
        import fcntl
        raw = fcntl.fcntl(fd, 50, b"\0" * 1024)  # F_GETPATH
        return raw.split(b"\0", 1)[0].decode(), "F_GETPATH"
    return os.path.realpath(fallback), "NAME_FALLBACK"  # pragma: no cover


def _posix_open(path: str, expect: str, allow_reparse: bool):
    flags = os.O_RDONLY | getattr(os, "O_CLOEXEC", 0)
    if not allow_reparse:
        flags |= getattr(os, "O_NOFOLLOW", 0)
    if expect == "dir":
        flags |= getattr(os, "O_DIRECTORY", 0)
    try:
        fd = os.open(path, flags)
    except OSError as exc:
        if exc.errno == errno.ELOOP:
            raise Deny("DENY_PATH_REPARSE_POINT") from None
        if exc.errno == errno.ENOENT:
            raise Deny("DENY_PATH_NOT_FOUND") from None
        if exc.errno == errno.ENOTDIR:
            raise Deny("DENY_PATH_KIND") from None
        raise Deny("DENY_PATH_UNREADABLE") from None
    try:
        st = os.fstat(fd)
        final, method = _posix_final_path(fd, path)
    finally:
        os.close(fd)
    kind = "dir" if stat.S_ISDIR(st.st_mode) else "file" if stat.S_ISREG(st.st_mode) else "other"
    # Un numéro d'inode peut être réutilisé après suppression : pour un fichier, la date de
    # changement d'état distingue le remplaçant. Pas pour un dossier, dont elle bouge à chaque ajout.
    identity = (st.st_dev, st.st_ino) if kind == "dir" else (st.st_dev, st.st_ino, st.st_ctime_ns)
    return final, identity, kind, method


def _reject_reparse_components(path: str) -> None:
    """Aucun composant du chemin (parents compris) ne peut être un lien ou une jonction."""
    current = path
    while True:
        try:
            st = os.lstat(current)
        except FileNotFoundError:
            raise Deny("DENY_PATH_NOT_FOUND") from None
        except OSError:
            raise Deny("DENY_PATH_UNREADABLE") from None
        if stat.S_ISLNK(st.st_mode) or getattr(st, "st_file_attributes", 0) & _FILE_ATTRIBUTE_REPARSE_POINT:
            raise Deny("DENY_PATH_REPARSE_POINT")
        parent = os.path.dirname(current)
        if parent == current:
            return
        current = parent


def resolve_target(raw: object, expect: str, options, parent: Target | None = None) -> Target:
    text = lexical_check(raw, options.d6_file_scope)
    if not os.path.isabs(text):
        if parent is None:
            raise Deny("DENY_PATH_NOT_ABSOLUTE")
        text = os.path.join(parent.final_path, text)
    path = os.path.abspath(text)

    if options.d7_path_check == "TEXT":
        # Option B de D7 : seul le texte est comparé ; les liens sont suivis sans être vus.
        exists = os.path.isdir(path) if expect == "dir" else os.path.isfile(path)
        if not exists:
            raise Deny("DENY_PATH_NOT_FOUND")
        target = Target(path, None, expect, "TEXT_ONLY")
    else:
        if not options.d7_allow_reparse_points:
            _reject_reparse_components(path)
        if os.name == "nt":  # pragma: no cover
            final, identity, kind, method = _windows_open(path, options.d7_allow_reparse_points,
                                                          options.d6_file_scope)
        else:
            final, identity, kind, method = _posix_open(path, expect, options.d7_allow_reparse_points)
        if kind != expect:
            raise Deny("DENY_PATH_KIND")
        target = Target(final, identity, kind, method)

    if parent is not None and not _same_or_inside(target.final_path, parent.final_path):
        raise Deny("DENY_PATH_OUTSIDE_ROOT")
    return target
