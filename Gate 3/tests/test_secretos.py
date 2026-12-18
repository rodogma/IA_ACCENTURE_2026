import re
from pathlib import Path
import subprocess
import zipfile


def test_archivos():
    patron = re.compile(rb"AIza[\w-]{35}|ghp_\w{30,}|sk-[\w-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?im:^\s*\w*(?:API_KEY|TOKEN|PASSWORD)\s*=\s*.{8,})")
    archivos = subprocess.check_output(["git","ls-files","-z","--cached","--others","--exclude-standard","--","."]).decode().split("\0")
    assert "servicio/main.py" in archivos
    for f in filter(None, archivos):
        p = Path(f)
        assert p.suffix not in (".pdf",".sqlite3",".pem",".mp4",".key",".webm") and not p.name.startswith(".env")
        if p.suffix == ".pptx":
            with zipfile.ZipFile(p) as z:
                assert not any(patron.search(z.read(x)) for x in z.namelist() if x.endswith(".xml"))
        else:
            assert not patron.search(p.read_bytes()), f
