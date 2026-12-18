"""Comprueba coherencia y completitud del registro de ejecución."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILE = ROOT / "docs" / "registro_ejecucion.md"
REQUIRED = ("Qué se observó", "Qué no se probó", "Siguiente paso")


def check(number: int, label: str, passed: bool, detail: str) -> bool:
    print(f"{'PASA' if passed else 'FALLA'} REG-{number} {label} -> {detail}")
    return passed


def main() -> int:
    if not FILE.exists():
        print("FALLA: falta docs/registro_ejecucion.md; genera primero una corrida real.")
        return 1
    text = FILE.read_text(encoding="utf-8")
    start, end = "<!-- INICIO AUTO: registrar_ejecucion.py -->", "<!-- FIN AUTO: registrar_ejecucion.py -->"
    auto = text.split(start, 1)[1].split(end, 1)[0] if start in text and end in text else ""
    manual_ok = all(f"## {title}" in text for title in REQUIRED)
    manual = []
    for title in REQUIRED:
        match = re.search(rf"## {re.escape(title)}\s*\n(.*?)(?=\n## |\Z)", text, re.S)
        body = match.group(1).strip() if match else ""
        manual.append(len(body) >= 40 and "[" not in body and "COMPLETAR" not in body.upper())
    a = check(1, "estructura y región automática", bool(auto) and manual_ok, "marcadores y tres secciones manuales presentes" if auto and manual_ok else "faltan marcadores o secciones")
    b = check(2, "reflexión manual completada", all(manual), "tres respuestas sustantivas" if all(manual) else "rellena las tres secciones; elimina los textos entre corchetes")
    commit = re.search(r"Commit evaluado: `([0-9a-f]{7,40})`", auto)
    repo = ROOT.parent.parent
    b41 = subprocess.run(["git", "cat-file", "-e", f"{commit.group(1)}:Modulo_3/bloque_41/compose.yaml"] if commit else ["git", "--no-pager", "status"], cwd=repo, capture_output=True, text=True)
    commit_ok = bool(commit and b41.returncode == 0)
    c = check(3, "commit registrado", commit_ok, "hash registrado contiene la composición del Bloque 41" if commit_ok else "el hash no corresponde a un commit que contenga el código del bloque; publica el código y vuelve a generar")
    count = re.search(r"Escenarios end-to-end: \*\*(\d+) de (\d+)\*\*", auto)
    rows = re.findall(r"^\| E-\d+ \|", auto, re.M)
    count_ok = bool(count and int(count.group(1)) <= int(count.group(2)) and int(count.group(2)) == len(rows))
    tests = re.search(r"Pruebas parciales: \*\*(\d+) aprobadas\*\*, \*\*(\d+) fallidas\*\*", auto)
    d = check(4, "resultados coherentes", count_ok and bool(tests) and int(tests.group(1)) > 0, f"{len(rows)} filas de escenarios y resumen de pruebas" if count_ok and tests else "filas o cantidades no coinciden")
    # La mención explícita de que un respaldo no se usó no exige su archivo.
    # Solo lo exige cuando el registro declara que se activó/usó.
    has_fallback = bool(re.search(r"\b(?:respaldo|fallback)\s+(?:activado|usado|utilizado)\b", auto, re.I))
    backup_ok = not has_fallback or (ROOT / "docs" / "respaldos.md").exists()
    e = check(5, "respaldo declarado", backup_ok, "no se declara fallback" if backup_ok and not has_fallback else "existe docs/respaldos.md" if backup_ok else "se menciona fallback y falta docs/respaldos.md")
    secrets = re.search(r"Archivos con patrón de secreto: \*\*0\*\*", auto)
    env = re.search(r".env rastreado por Git: \*\*no\*\*", auto)
    f = check(6, "revisión de secretos", bool(secrets and env), "sin patrones detectados y .env fuera de Git" if secrets and env else "resuelve los secretos o el seguimiento de .env")
    total = sum((a, b, c, d, e, f))
    print(f"\n{total} de 6 comprobaciones cumplidas")
    return 0 if total == 6 else 1


if __name__ == "__main__":
    raise SystemExit(main())
