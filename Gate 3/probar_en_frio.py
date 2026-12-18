"""Descarga un clon local del commit, instala y prueba el servicio aislado."""
import os
import subprocess as sp
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    repo = sp.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    clon = Path(tmp) / "clon"
    sp.run(["git", "clone", "--quiet", "--no-local", "--depth", "1", repo, str(clon)], check=True)
    raiz = clon / "Gate 3"
    env = dict(os.environ, PYTHONUTF8="1", FOLIO_MODELO="extractivo")
    env.pop("PYTHONPATH", None)
    py = Path(tmp) / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    sp.run([sys.executable, "-m", "venv", str(py.parents[1])], check=True)
    for orden in [["-m", "pip", "install", "-q", "-r", "requirements-dev.txt"],
                  ["-m", "servicio.preparar"], ["-m", "pytest", "-q"],
                  ["ensayo_demo.py"]]:
        sp.run([str(py), *orden], cwd=raiz, env=env, check=True)
    print("5 de 5 pasos cumplidos")
