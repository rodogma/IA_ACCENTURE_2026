"""Genera el registro de una corrida real del Bloque 41.

Ejecutar con Docker Compose levantado: python registrar_ejecucion.py --escribir
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import ejecutar_escenarios as ee

ROOT = Path(__file__).resolve().parent
REGISTRO = ROOT / "docs" / "registro_ejecucion.md"


def comando(args: list[str]) -> tuple[int, str]:
    p = subprocess.run(args, cwd=ROOT, text=True, capture_output=True)
    return p.returncode, (p.stdout + p.stderr).strip()


def git(*args: str) -> str:
    code, out = comando(["git", *args])
    return out if code == 0 else "no disponible"


def servicios_compose() -> tuple[list[dict], str]:
    code, out = comando(["docker", "compose", "ps", "--format", "json"])
    if code:
        return [], out or "Docker Compose no está disponible"
    try:
        # Compose suele emitir un objeto JSON por línea.
        try:
            data = json.loads(out)
            rows = data if isinstance(data, list) else [data]
        except json.JSONDecodeError:
            rows = [json.loads(line) for line in out.splitlines() if line.strip()]
        return rows, ""
    except (json.JSONDecodeError, TypeError):
        return [], f"No pude interpretar docker compose ps: {out}"


def pruebas() -> tuple[int, int, str]:
    code, out = comando([sys.executable, "-m", "pytest", "-q", "tests/parciales"])
    match = re.search(r"(\d+) passed(?:, (\d+) failed)?", out)
    passed = int(match.group(1)) if match else 0
    failed = int(match.group(2) or 0) if match else (0 if code == 0 else 1)
    return passed, failed, out


def hash_secretos() -> list[str]:
    """Busca patrones de claves típicos, sin imprimir el valor encontrado."""
    patrones = [
        re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
        re.compile(r"(?i)(?:api[_-]?key|token|password|secret)\s*[:=]\s*['\"]?(?!\$\{)[A-Za-z0-9_./+=-]{16,}"),
    ]
    hallazgos = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.name in {".env", "registro_ejecucion.md"}:
            continue
        if any(part in {".git", ".venv", "__pycache__", ".pytest_cache"} for part in path.parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            continue
        if any(pattern.search(content) for pattern in patrones):
            hallazgos.append(path.relative_to(ROOT).as_posix())
    return hallazgos


def generar() -> tuple[str, bool]:
    escenarios = ee.correr("interfaz")
    cumplidos = sum(not row["motivos"] for row in escenarios)
    servicios, error_docker = servicios_compose()
    healthy = bool(servicios) and all(
        "healthy" in str(row.get("Health", row.get("Status", ""))).lower()
        or "healthy" in str(row.get("status", "")).lower()
        for row in servicios
    )
    tests_ok, tests_fallidos, salida_tests = pruebas()
    commit = git("rev-parse", "HEAD")
    branch = git("branch", "--show-current")
    secretos = hash_secretos()
    env_tracked = git("ls-files", "--error-unmatch", ".env") != "no disponible"
    fecha = datetime.now().astimezone().isoformat(timespec="seconds")
    rows = "\n".join(
        f"| {r['id']} | {r['categoria']} | {r['estado']} | {'PASA' if not r['motivos'] else 'FALLA'} |"
        for r in escenarios
    )
    service_lines = "\n".join(
        f"| {x.get('Service', x.get('Name', 'servicio'))} | {x.get('State', x.get('Status', 'sin estado'))} | {x.get('Health', 'no informado')} |"
        for x in servicios
    ) or f"| Docker Compose | FALLA | {error_docker or 'sin contenedores'} |"
    components = """| Componente | Clasificación | Evidencia |
|---|---|---|
| API FastAPI y validación | Real | Servicio `servicio.main` empaquetado en Docker |
| Interfaz HTTP | Real | Servicio `interfaz.main` empaquetado en Docker |
| Recuperación de evidencia | Simulada | Fragmentos locales definidos en `servicio/cadena.py` |
| Modelo generativo | Simulado | `ModeloSimulado`; no realiza llamadas a Gemini ni requiere clave |
| Manual y pedidos | Simulados | Datos de ejemplo del proyecto |
| Respaldo alternativo | No usado | No se activó ruta de respaldo en esta implementación |"""
    all_ok = cumplidos == len(escenarios) and healthy and tests_ok > 0 and tests_fallidos == 0 and not secretos and not env_tracked
    report = f"""<!-- INICIO AUTO: registrar_ejecucion.py -->
## Evidencia automática

- Fecha local: `{fecha}`
- Commit evaluado: `{commit}` (rama `{branch}`)
- Escenarios end-to-end: **{cumplidos} de {len(escenarios)}** por la interfaz.
- Pruebas parciales: **{tests_ok} aprobadas**, **{tests_fallidos} fallidas**.
- Salud del stack: **{'PASA' if healthy else 'FALLA'}**.
- .env rastreado por Git: **{'sí, corregir antes de publicar' if env_tracked else 'no'}**.
- Archivos con patrón de secreto: **{len(secretos)}**{': ' + ', '.join(secretos) if secretos else ''}.
- Evaluación automática: **{'PASA' if all_ok else 'FALLA / corrida incompleta'}**.

### Estado de contenedores

| Servicio | Estado | Salud |
|---|---|---|
{service_lines}

### Componentes y tipo de evidencia

{components}

### Escenarios ejecutados

| ID | Categoría | HTTP | Resultado |
|---|---|---:|---|
{rows}

### Pruebas parciales

```text
{salida_tests or 'No se pudo ejecutar pytest.'}
```

<!-- FIN AUTO: registrar_ejecucion.py -->

## Qué se observó

[Describe con tus palabras qué ocurrió durante la ejecución y cualquier diferencia visible.]

## Qué no se probó

[Indica límites reales de esta corrida: integraciones externas, datos o condiciones que no se ejercitaron.]

## Siguiente paso

[Anota una acción concreta basada en los resultados obtenidos.]
"""
    return report, all_ok


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--escribir", action="store_true", help="actualiza docs/registro_ejecucion.md")
    args = parser.parse_args()
    report, ok = generar()
    if args.escribir:
        REGISTRO.parent.mkdir(parents=True, exist_ok=True)
        REGISTRO.write_text(report, encoding="utf-8")
        print(f"Registro actualizado: {REGISTRO.relative_to(ROOT)}")
    else:
        print(report)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
