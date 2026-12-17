"""Lance tout pour l'interpréteur courant (Windows : ``py -3.13 run_all.py``).

1. Suite officielle (sources non modifiées) ; 2. tests du prototype ; 3. sondes proto ;
4. sondes base (écarts attendus) ; 5. sondes Windows réelles (ignorées hors Windows).
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
OUT = HERE / "resultats"


def run(name, args, cwd):
    env = dict(os.environ, PYTHONPATH=os.pathsep.join([str(HERE), str(PROJECT / "src")]),
               XDG_DATA_HOME=tempfile.mkdtemp(prefix="xdg-"), LOCALAPPDATA=tempfile.mkdtemp(prefix="lad-"))
    proc = subprocess.run([sys.executable, "-B", *args], cwd=cwd, env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    version = "%d.%d" % sys.version_info[:2]
    (OUT / f"{name}-{version}.txt").write_text(proc.stdout + proc.stderr, encoding="utf-8")
    last = [line for line in (proc.stdout + proc.stderr).splitlines() if line.strip()][-1:]
    print(f"[{'OK' if proc.returncode == 0 else 'CODE ' + str(proc.returncode)}] {name}: {last[0] if last else ''}")
    return proc.returncode


def main():
    OUT.mkdir(exist_ok=True)
    codes = [
        run("suite-officielle", ["-m", "unittest", "discover", "-s", "tests"], PROJECT),
        run("tests-proto", ["-m", "unittest", "discover", "-s", "tests"], HERE),
        run("sondes-proto", ["sondes/sonde_auth_d3_d8.py", "--cible", "proto"], HERE),
        run("sondes-windows", ["sondes/sonde_windows.py"], HERE),
    ]
    run("sondes-base-ecarts-attendus", ["sondes/sonde_auth_d3_d8.py", "--cible", "base"], HERE)
    print("Résultats dans", OUT)
    return 1 if any(codes) else 0


if __name__ == "__main__":
    raise SystemExit(main())
