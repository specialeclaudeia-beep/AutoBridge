"""Sondes Windows réelles D6/D7 et capture du SID. Ignorées hors Windows (NON_EXECUTED).

Usage : py -B sondes\\sonde_windows.py
"""
from __future__ import annotations

import ctypes
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "src")]


def main() -> int:
    if os.name != "nt":
        print("NON_EXECUTED : sondes Windows ignorées sur", sys.platform)
        return 0
    from auth_proto.errors import Deny
    from auth_proto.options import RECOMMENDED
    from auth_proto.paths import resolve_target
    from auth_proto.principal import capture_os_principal

    rows = []
    base = Path(tempfile.mkdtemp(prefix="auth-win-"))
    try:
        long_dir = base / "Dossier au nom tres long"
        long_dir.mkdir()
        (long_dir / "rapport.txt").write_text("demo", encoding="utf-8")
        outside = base / "dehors"
        outside.mkdir()

        def outcome(raw, expect="dir"):
            try:
                t = resolve_target(raw, expect, RECOMMENDED)
                return ["OK", t.final_path]
            except Deny as exc:
                return [exc.code, None]

        ok_long = outcome(str(long_dir))
        rows.append(("W-01", "Nom long accepté, chemin final réel", ok_long[0] == "OK", ok_long))
        buffer = ctypes.create_unicode_buffer(32768)
        ctypes.windll.kernel32.GetShortPathNameW(str(long_dir), buffer, 32768)
        short = buffer.value
        if short and short != str(long_dir):
            r = outcome(short)
            rows.append(("W-02", "Nom court 8.3 : même chemin final que le nom long", r == ok_long, [short, r]))
        else:
            rows.append(("W-02", "Nom court 8.3 indisponible sur ce volume", None, short))
        r = outcome(str(long_dir).upper())
        rows.append(("W-03", "Casse différente : même chemin final", r == ok_long, r))
        junction = base / "jonction"
        made = subprocess.run(["cmd", "/c", "mklink", "/J", str(junction), str(outside)],
                              capture_output=True, text=True).returncode == 0
        if made:
            r = outcome(str(junction))
            rows.append(("W-04", "Jonction vers l'extérieur refusée", r[0] == "DENY_PATH_REPARSE_POINT", r))
            r = outcome(str(junction / ".." / long_dir.name))
            rows.append(("W-05", "Jonction dans le chemin (parent) refusée ou neutralisée", r[0] != "OK" or r == ok_long, r))
        else:
            rows.append(("W-04", "Jonction impossible à créer", None, None))
        link = base / "lien"
        try:
            os.symlink(outside, link, target_is_directory=True)
            r = outcome(str(link))
            rows.append(("W-06", "Lien symbolique dossier refusé", r[0] == "DENY_PATH_REPARSE_POINT", r))
        except OSError:
            rows.append(("W-06", "Lien symbolique non créable (droit ou mode développeur)", None, None))
        r = outcome(str(long_dir / "rapport.txt") + ":flux", "file")
        rows.append(("W-07", "Flux alternatif refusé", r[0] == "DENY_PATH_ALT_STREAM", r))
        r = outcome(str(base / "nul"), "file")
        rows.append(("W-08", "Nom réservé NUL refusé", r[0] == "DENY_PATH_DEVICE", r))
        p = capture_os_principal()
        rows.append(("W-09", "Principal = SID du jeton du processus", p.os_account_ref.startswith("sid:S-1-"),
                     [p.authentication_method, p.principal_id]))
    finally:
        shutil.rmtree(base, ignore_errors=True)
    ok = 0
    for pid, title, passed, detail in rows:
        label = "SKIP" if passed is None else ("OK" if passed else "ECART")
        ok += passed is True
        print(f"{label:5} {pid} {title} :: {json.dumps(detail, ensure_ascii=False)}")
    print(f"\nWindows — {ok}/{sum(p is not None for *_, p, _ in rows)} OK")
    return 0 if all(p is not False for _, _, p, _ in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
