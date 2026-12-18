"""Comprueba el bloque sin imprimir valores sensibles."""
import re
import subprocess
import sys
from pathlib import Path

PATRON = re.compile(
    r"AIza[\w-]{35}|gh[pousr]_[\w]{30,}|sk-[\w-]{32,}|-----BEGIN (?:RSA |EC )?PRIVATE KEY-----"
    r"|(?im:^\s*(?:export\s+)?[\w]*(?:API_KEY|TOKEN|PASSWORD|SECRET)\s*[:=]\s*['\"]?(?!\$\{)[a-zA-Z0-9_/-]{8,})"
)


def comando(*args):
    return subprocess.check_output(args, text=True, stderr=subprocess.PIPE).strip()


def fuentes():
    archivos = comando("git", "ls-files", "-z", "--cached", "--others",
                       "--exclude-standard", "--", ".").split("\0")
    for nombre in filter(None, archivos):
        p = Path(nombre)
        if p.is_symlink() or p.name == ".env" or p.suffix in (".pem", ".key"):
            return False
        if PATRON.search(p.read_text(encoding="utf-8", errors="ignore")):
            return False
    return True


if __name__ == "__main__":
    ok = fuentes()
    print("PASA" if ok else "FALLA", "búsqueda de secretos en el bloque")
    sys.exit(0 if ok else 1)
