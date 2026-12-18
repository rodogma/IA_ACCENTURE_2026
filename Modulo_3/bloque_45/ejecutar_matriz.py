"""Ejecuta una Matriz de Pruebas y deja el resultado en un registro.

Uso:
    python ejecutar_matriz.py [--matriz matriz_pruebas]
                              [--url http://127.0.0.1:8000]
                              [--escribir]
Sin --url, usa la aplicacion en memoria: no necesita servicio ni red.
"""

import hashlib
import importlib
import json
import sys
import time
from datetime import date
from pathlib import Path

CLASIFICACIONES = ("defecto", "expectativa", "limitacion", "entorno")


def cargar(nombre="matriz_pruebas"):
    """Importa el modulo que define MATRIZ."""
    return importlib.import_module(nombre).MATRIZ


def registro_de(nombre):
    return Path("docs") / f"{nombre}.md"


def abrir_cliente(url=None):
    """Devuelve un cliente con .request(), en memoria o por red."""
    if url:
        import httpx2

        return httpx2.Client(base_url=url, timeout=10)
    from fastapi.testclient import TestClient

    from servicio.main import app

    return TestClient(app, raise_server_exceptions=False)

def motivos_de_falla(esperado, respuesta):
    """Devuelve por que no se cumple lo esperado (vacia: cumple)."""
    motivos = []
    if respuesta.status_code != esperado["estado"]:
        motivos.append(
            f"estado {respuesta.status_code}, "
            f"se esperaba {esperado['estado']}"
        )
    for texto in esperado.get("contiene", []):
        if texto not in respuesta.text:
            motivos.append(f"falta {texto!r}")
    for texto in esperado.get("no_contiene", []):
        if texto in respuesta.text:
            motivos.append(f"no debia aparecer {texto!r}")
    if "fuentes" in esperado:
        try:
            datos = respuesta.json()
            fuentes = datos.get("fuentes") if isinstance(datos, dict) else None
        except ValueError:
            fuentes = None
        if fuentes != esperado["fuentes"]:
            motivos.append(
                f"fuentes {fuentes}, "
                f"se esperaba {esperado['fuentes']}"
            )
    return motivos
def ejecutar(cliente, matriz):
    """Ejecuta cada escenario y devuelve su resultado."""
    resultados = []
    for e in matriz:
        p = e["peticion"]
        inicio = time.perf_counter()
        try:
            r = cliente.request(
                p["metodo"], p["ruta"], json=p.get("json")
            )
            motivos = motivos_de_falla(e["esperado"], r)
            estado = r.status_code
        except Exception as error:  # fallo el entorno, no el servicio
            motivos = [f"sin respuesta: {type(error).__name__}"]
            estado = 0
        ms = round((time.perf_counter() - inicio) * 1000)
        resultados.append(
            {
                "id": e["id"],
                "tipo": e["tipo"],
                "estado": estado,
                "ms": ms,
                "resultado": "PASA" if not motivos else "FALLA",
                "motivos": motivos,
                "hallazgo": e.get("hallazgo"),
            }
        )
    return resultados

def huella(matriz):
    """Identifica la matriz: cambia si cambia cualquier escenario."""
    texto = json.dumps(matriz, sort_keys=True, ensure_ascii=True)
    return hashlib.sha256(texto.encode()).hexdigest()[:12]


def resumen(resultados):
    pasan = sum(1 for r in resultados if r["resultado"] == "PASA")
    return pasan, len(resultados)


def imprimir(resultados):
    for r in resultados:
        print(
            f"{r['resultado']:5} {r['id']} {r['tipo']:8} "
            f"{r['estado']:3} {r['ms']:4} ms"
        )
        for motivo in r["motivos"]:
            print(f"      -> {motivo}")
    pasan, total = resumen(resultados)
    print(f"\nEscenarios: {pasan} de {total} cumplidos")


def valor(argumentos, opcion, por_omision=None):
    if opcion in argumentos:
        return argumentos[argumentos.index(opcion) + 1]
    return por_omision


def describir_peticion(p):
    cuerpo = ""
    if "json" in p:
        cuerpo = " " + json.dumps(p["json"], ensure_ascii=False)
    texto = f"{p['metodo']} {p['ruta']}{cuerpo}"
    pregunta = p.get("json", {}).get("pregunta", "")
    if len(pregunta) > 100 and len(set(pregunta)) == 1:
        return f"{p['metodo']} {p['ruta']} · pregunta = {pregunta[0]!r} × {len(pregunta)}"
    return texto


def describir_esperado(e):
    partes = [str(e["estado"])]
    for texto in e.get("contiene", []):
        partes.append(f"contiene {texto!r}")
    for texto in e.get("no_contiene", []):
        partes.append(f"excluye {texto!r}")
    if "fuentes" in e:
        partes.append(f"fuentes {e['fuentes']}")
    return "; ".join(partes)


def escribir_registro(resultados, matriz, ruta):
    pasan, total = resumen(resultados)
    por_id = {e["id"]: e for e in matriz}
    lineas = [
        "# Matriz de Pruebas",
        "",
        f"Fecha: {date.today().isoformat()}", "",
        f"Huella de la matriz: {huella(matriz)}", "",
        f"Escenarios: {pasan} de {total} cumplidos",
        "",
        "| ID | Tipo | Escenario | Petición | Esperado | Cubre "
        "| HTTP real | Resultado | Hallazgo |",
        "|---|---|---|---|---|---|---:|:---:|---|",
    ]
    for r in resultados:
        e = por_id[r["id"]]
        h = r["hallazgo"]
        hallazgo = ""
        if h:
            hallazgo = f"{h['clasificacion']}: {h['decision']}"
        detalles = "; ".join(filter(None, [hallazgo, *r["motivos"]]))
        celdas = [
            r["id"], r["tipo"], e["escenario"],
            f"`{describir_peticion(e['peticion'])}`",
            describir_esperado(e["esperado"]), ", ".join(e["cubre"]),
            str(r["estado"]), r["resultado"], detalles or "—",
        ]
        limpias = [c.replace("|", r"\|").replace("\n", "<br>") for c in celdas]
        lineas.append("| " + " | ".join(limpias) + " |")
    ruta.parent.mkdir(exist_ok=True)
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def main(argumentos):
    nombre = valor(argumentos, "--matriz", "matriz_pruebas")
    matriz = cargar(nombre)
    with abrir_cliente(valor(argumentos, "--url")) as cliente:
        resultados = ejecutar(cliente, matriz)
    imprimir(resultados)
    if "--escribir" in argumentos:
        ruta = registro_de(nombre)
        escribir_registro(resultados, matriz, ruta)
        print(f"Registro escrito en {ruta}")
    pasan, total = resumen(resultados)
    return 0 if pasan == total else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
