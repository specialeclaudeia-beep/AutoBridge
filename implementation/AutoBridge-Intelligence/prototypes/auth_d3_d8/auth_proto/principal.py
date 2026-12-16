"""Principal capturé par l'hôte depuis l'identité OS (D1/D2), jamais depuis la demande."""
from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class PrincipalContext:
    principal_id: str
    os_account_ref: str
    authentication_method: str
    principal_kind: str = "OS_ACCOUNT"
    schema_version: int = 1


def _windows_sid() -> str:  # pragma: no cover - non exécuté sous Linux
    import ctypes
    from ctypes import wintypes

    advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.GetCurrentProcess.restype = wintypes.HANDLE
    token = wintypes.HANDLE()
    if not advapi32.OpenProcessToken(kernel32.GetCurrentProcess(), 0x0008, ctypes.byref(token)):
        raise OSError(ctypes.get_last_error(), "OpenProcessToken")
    try:
        size = wintypes.DWORD()
        advapi32.GetTokenInformation(token, 1, None, 0, ctypes.byref(size))
        buffer = ctypes.create_string_buffer(size.value)
        if not advapi32.GetTokenInformation(token, 1, buffer, size, ctypes.byref(size)):
            raise OSError(ctypes.get_last_error(), "GetTokenInformation")
        sid_pointer = ctypes.cast(buffer, ctypes.POINTER(ctypes.c_void_p))[0]
        text = wintypes.LPWSTR()
        if not advapi32.ConvertSidToStringSidW(ctypes.c_void_p(sid_pointer), ctypes.byref(text)):
            raise OSError(ctypes.get_last_error(), "ConvertSidToStringSidW")
        try:
            return text.value
        finally:
            kernel32.LocalFree(text)
    finally:
        kernel32.CloseHandle(token)


def capture_os_principal() -> PrincipalContext:
    """Capture du compte réel du processus. Échec = exception (donc refus)."""
    if os.name == "nt":
        reference, method = f"sid:{_windows_sid()}", "WINDOWS_PROCESS_TOKEN"
    else:
        reference, method = f"uid:{os.geteuid()}", "POSIX_EFFECTIVE_UID"
    principal_id = "P-" + hashlib.sha256(reference.encode("utf-8")).hexdigest()[:24]
    return PrincipalContext(principal_id, reference, method)


def principal_for_tests(name: str) -> PrincipalContext:
    """Principal factice des sondes. Ne prouve rien sur la capture OS (AUTH-33 natif non exécuté)."""
    reference = f"test:{name}"
    principal_id = "P-" + hashlib.sha256(reference.encode("utf-8")).hexdigest()[:24]
    return PrincipalContext(principal_id, reference, "TEST_INJECTED")
