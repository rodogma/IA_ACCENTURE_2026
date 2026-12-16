import re
import shlex
import sys
from pathlib import Path


def instrucciones(texto):
    lineas = (linea.strip() for linea in texto.splitlines())
    limpio = "\n".join(l for l in lineas if l and not l.startswith("#"))
    for linea in limpio.replace("\\\n", " ").splitlines():
        nombre, *args = linea.split(maxsplit=1)
        yield nombre.upper(), args[0] if args else ""


def ejecutar(ruta="Dockerfile"):
    ruta = Path(ruta)
    ins = list(instrucciones(ruta.read_text(encoding="utf-8-sig")))
    ultimo = dict(ins)
    base = ultimo.get("FROM", "").split(" AS ")[0]
    etiqueta = base.split("/")[-1].partition(":")[2]
    usuario = ultimo.get("USER", "").split(":")[0].lower()
    cmd = ultimo.get("CMD", "")
    salud = ultimo.get("HEALTHCHECK", "")
    ignorar = ruta.with_name(".dockerignore")
    patrones = set()
    if ignorar.exists():
        patrones = set(ignorar.read_text(encoding="utf-8-sig").splitlines())

    copia = instalacion = codigo = len(ins)
    secretos = []
    for i, (op, valor) in enumerate(ins):
        if op in ("COPY", "ADD"):
            if valor.split()[:-1] == ["requirements.txt"]:
                copia = min(copia, i)
            else:
                codigo = min(codigo, i)
        if op == "RUN" and re.search(r"pip install .*?-r\s+requirements\.txt\b", valor):
            instalacion = min(instalacion, i)
        if op in ("ENV", "ARG"):
            for j, campo in enumerate(shlex.split(valor)):
                clave = campo.partition("=")[0]
                if (j == 0 or "=" in campo) and re.search("KEY|TOKEN|SECRET|PASSWORD", clave, re.I):
                    secretos.append(clave)

    reglas = [
        (re.match(r"\d", etiqueta), "base con version fija", base),
        (copia < instalacion < codigo < len(ins), "dependencias antes del codigo",
         "COPY requirements.txt, RUN pip install, COPY del codigo"),
        (re.search(r'--host["\s,=]+0\.0\.0\.0\b', cmd), "escucha externa", "--host 0.0.0.0"),
        (usuario and usuario not in ("root", "0") and not usuario.startswith("$"),
         "usuario sin privilegios", usuario or "falta USER"),
        (not secretos, "sin secretos en ENV o ARG", ", ".join(secretos) or "sin nombres sospechosos"),
        ({".env", ".git", ".venv"} <= patrones, "exclusiones en .dockerignore", ".env .git .venv"),
        ("CMD" in salud and "/salud" in salud, "HEALTHCHECK", "consulta /salud"),
    ]
    total = 0
    for n, (ok, regla, detalle) in enumerate(reglas, 1):
        print(f"{'PASA ' if ok else 'FALLA'} DF-{n} {regla} -> {detalle}")
        total += int(bool(ok))
    print(f"{total} de {len(reglas)} reglas cumplidas")
    return total == len(reglas)


if __name__ == "__main__":
    try:
        sys.exit(0 if ejecutar(*sys.argv[1:]) else 1)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
