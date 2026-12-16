"""Comprueba el bloque sin imprimir valores sensibles."""
import json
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


def exclusion():
    return (comando("git", "check-ignore", "--no-index", ".env") == ".env"
            and not comando("git", "ls-files", "--", ".env")
            and all(".env" in Path(f).read_text().splitlines()
                    for f in (".dockerignore", "interfaz/.dockerignore")))


def ejemplo():
    valores = dict(l.split("=", 1) for l in Path(".env.example").read_text().splitlines()
                   if l and not l.startswith("#"))
    return valores.get("GEMINI_API_KEY") == "" and bool(valores.get("ENTORNO"))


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


def metadatos(imagen):
    info = json.loads(comando("docker", "image", "inspect", imagen))[0]
    historial = comando("docker", "history", "--no-trunc", "--format", "{{.CreatedBy}}", imagen)
    return (not any(re.search("API_KEY|TOKEN|PASSWORD|SECRET", v.partition("=")[0], re.I)
                    for v in info["Config"].get("Env", []))
            and not PATRON.search(historial) and "GEMINI_API_KEY" not in historial)


def contenido(imagen):
    prueba = """from pathlib import Path
import re, sys
for p in Path('/app').rglob('*'):
    if p.name.startswith('.env') or p.name == '.git' or p.suffix in ('.key', '.pem'):
        sys.exit(1)
    if p.is_file() and re.search(sys.argv[1], p.read_text(errors='ignore')):
        sys.exit(1)
"""
    comando("docker", "run", "--rm", "--network", "none", "--entrypoint",
            "python", imagen, "-c", prueba, PATRON.pattern)
    return True


def ejecutar(imagen):
    pruebas = [("exclusiones de Git y Docker", exclusion),
               ("ejemplo sin clave", ejemplo), ("archivos del bloque", fuentes),
               ("configuracion e historial de imagen", lambda: metadatos(imagen)),
               ("archivos de /app", lambda: contenido(imagen))]
    total = 0
    for i, (nombre, prueba) in enumerate(pruebas, 1):
        try:
            ok = prueba()
        except (OSError, subprocess.CalledProcessError, ValueError):
            ok = False
            nombre += " (revisa Git, Docker y la imagen local)"
        print(f"{'PASA' if ok else 'FALLA'} SEC-{i} {nombre}")
        total += int(ok)
    print(f"{total} de 5 comprobaciones cumplidas")
    return total == 5


if __name__ == "__main__":
    sys.exit(0 if ejecutar(sys.argv[1] if len(sys.argv) > 1 else "asistente-soporte/api:0.3") else 1)
