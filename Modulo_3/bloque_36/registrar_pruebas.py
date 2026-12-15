import json
import sys
from datetime import date
from pathlib import Path

import httpx2

from casos import CASOS, ejecutar_caso

RUTA = Path("docs/registro_pruebas.md")
ESTADOS_OBLIGATORIOS = (404, 405, 422)


def verificar_cobertura(casos):
    errores = []
    validos = [c for c in casos if c["id"].startswith("V-") and 200 <= c["estado"] < 300]
    invalidos = [c for c in casos if c["id"].startswith("I-") and c["estado"] >= 400]
    if len({c["id"] for c in casos}) != len(casos):
        errores.append("hay identificadores repetidos")
    if len(validos) < 3:
        errores.append(f"hay {len(validos)} casos válidos y se piden 3")
    if len(invalidos) < 5:
        errores.append(f"hay {len(invalidos)} casos inválidos y se piden 5")
    estados = {c["estado"] for c in invalidos}
    for estado in ESTADOS_OBLIGATORIOS:
        if estado not in estados:
            errores.append(f"ningún caso inválido espera el estado {estado}")
    return errores


def describir(caso):
    cuerpo = caso.get("contenido")
    if cuerpo is None and "json" in caso:
        cuerpo = json.dumps(caso["json"], ensure_ascii=False)
    texto = f"{caso['metodo']} {caso['ruta']}"
    if cuerpo:
        texto += " " + (cuerpo if len(cuerpo) <= 40 else cuerpo[:40] + "...")
    return texto.replace("|", "/").replace("\n", " ")


def registrar(base_url):
    filas = []
    cumplidos = 0
    with httpx2.Client(base_url=base_url, timeout=10) as cliente:
        for caso in CASOS:
            ok, estado, _ = ejecutar_caso(cliente, caso)
            cumplidos += int(ok)
            veredicto = "PASA" if ok else "FALLA"
            filas.append(
                f"| {caso['id']} | {caso['descripcion']} | `{describir(caso)}` "
                f"| {caso['estado']} | {estado} | {veredicto} |"
            )
    lineas = [
        "# Registro de pruebas de la API",
        "",
        f"- Fecha: {date.today()}",
        f"- Servicio probado: Asistente de soporte en {base_url} (cliente: httpx2)",
        f"- Resultado: {cumplidos} de {len(filas)} casos cumplidos",
        "",
        "| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |",
        "|---|---|---|---|---|---|",
        *filas,
    ]
    RUTA.parent.mkdir(exist_ok=True)
    RUTA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return cumplidos, len(filas)


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
    errores = verificar_cobertura(CASOS)
    for error in errores:
        print("ERROR:", error)
    if errores:
        sys.exit(1)
    try:
        cumplidos, total = registrar(base)
    except httpx2.ConnectError:
        sys.exit(f"No se pudo conectar a {base}. Arranca el servicio.")
    print(f"Registro escrito en {RUTA.as_posix()}: {cumplidos} de {total} casos")
    sys.exit(0 if cumplidos == total else 1)
