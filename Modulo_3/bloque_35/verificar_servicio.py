import logging
import re
from functools import lru_cache
from io import StringIO
from time import perf_counter

from fastapi.testclient import TestClient

from servicio.main import app

cliente = TestClient(app)
PREGUNTA = "¿Cuál es el plazo para devolver un producto?"
SIN_DATOS = "¿Venden gift cards?"


def consultar(pregunta):
    r = cliente.post("/consultas", json={"pregunta": pregunta})
    r.raise_for_status()
    return r.json()


def docs_navegables():
    rutas = cliente.get("/openapi.json").json()["paths"]
    ok = cliente.get("/docs").status_code == 200
    for ruta, metodo, grupo in [
        ("/salud", "get", "sistema"),
        ("/consultas", "post", "consultas"),
        ("/envios/{pedido_id}", "get", "envios"),
    ]:
        operacion = rutas[ruta][metodo]
        ok = ok and grupo in operacion["tags"] and bool(operacion["summary"])
    return ok, sorted(rutas)


def campos_documentados():
    modelos = cliente.get("/openapi.json").json()["components"]["schemas"]
    faltan = [
        f"{modelo}.{campo}"
        for modelo in ("Consulta", "Respuesta", "EstadoEnvio", "Salud")
        for campo, datos in modelos[modelo]["properties"].items()
        if not datos.get("description")
    ]
    ejemplos = modelos["Consulta"]["properties"]["pregunta"]["examples"]
    return not faltan and PREGUNTA in ejemplos, f"sin descripción={faltan}, ejemplos={ejemplos}"


def ca_01():
    datos = consultar(PREGUNTA)
    return set(datos) == {"respuesta", "fuentes"}, sorted(datos)


def ca_02():
    datos = consultar(PREGUNTA)
    return "manual.pdf" in datos["fuentes"] and "30 días" in datos["respuesta"], datos


def ca_03():
    datos = consultar(SIN_DATOS)
    return datos["fuentes"] == [] and "No encuentro" in datos["respuesta"], datos


def envio():
    r = cliente.get("/envios/PED-1001")
    datos = r.json()
    return r.status_code == 200 and datos["pedido_id"] == "PED-1001" and "tránsito" in datos["estado"], datos


@lru_cache(maxsize=1)
def medir_lote():
    salida = StringIO()
    registro = logging.getLogger("servicio")
    capturador = logging.StreamHandler(salida)
    registro.addHandler(capturador)
    tiempos = []
    try:
        for pregunta in [PREGUNTA, "¿Cuánto tardan los envíos?", SIN_DATOS] * 3 + [PREGUNTA]:
            inicio = perf_counter()
            consultar(pregunta)
            tiempos.append(perf_counter() - inicio)
    finally:
        registro.removeHandler(capturador)
    return tiempos, salida.getvalue().splitlines()


def ca_05():
    tiempos, _ = medir_lote()
    rapidas = sum(t < 5 for t in tiempos)
    return rapidas >= 9, f"{rapidas}/10 bajo 5 s, máximo {max(tiempos):.3f} s"


def ca_06():
    _, lineas = medir_lote()
    validas = sum(bool(re.fullmatch(r"longitud=\d+ fuentes=\d+", linea)) for linea in lineas)
    return validas == len(lineas) == 10, f"{validas}/{len(lineas)} registros solo con conteos"


COMPROBACIONES = [
    ("DOC-1", "Documentación y grupos", docs_navegables),
    ("DOC-2", "Descripciones y ejemplo", campos_documentados),
    ("CA-01", "Contrato JSON", ca_01),
    ("CA-02", "Plazo y fuente", ca_02),
    ("CA-03", "Consulta sin información", ca_03),
    ("RF-03", "Envío simulado", envio),
    ("CA-05", "Tiempo de respuesta", ca_05),
    ("CA-06", "Privacidad del registro", ca_06),
]


def ejecutar(comprobaciones):
    medir_lote.cache_clear()
    cumplidas = 0
    for codigo, descripcion, prueba in comprobaciones:
        try:
            ok, evidencia = prueba()
        except Exception as error:
            ok, evidencia = False, f"{type(error).__name__}: {error}"
        print("PASA" if ok else "FALLA", codigo, descripcion, "->", evidencia)
        cumplidas += int(ok)
    print(f"\n{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas")
    return cumplidas == len(comprobaciones)


if __name__ == "__main__":
    raise SystemExit(0 if ejecutar(COMPROBACIONES) else 1)
