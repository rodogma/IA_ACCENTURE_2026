import json
import logging
import os
import re
import unicodedata
from urllib.request import Request, urlopen

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel, ConfigDict, Field

from .indice import LOCAL_STORAGE_ROOT, search_documents, _query_terms

app = FastAPI(title="Folio | Consulta documental", version="1.0")
INDICE = LOCAL_STORAGE_ROOT / "demo.sqlite3"
LOG = logging.getLogger("folio")
SIN = {"respuesta": "Sin evidencia suficiente.", "fuentes": []}


class Pregunta(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    pregunta: str = Field(min_length=3, max_length=400)


class Cita(BaseModel):
    archivo: str
    pagina: int


class Respuesta(BaseModel):
    respuesta: str
    fuentes: list[Cita]


@app.exception_handler(RequestValidationError)
async def invalida(request, exc):
    return JSONResponse({"detalle": "Escribe una pregunta de 3 a 400 caracteres."}, 422)


def normal(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.casefold())
                   if not unicodedata.combining(c))


def peligro(texto):
    return re.search(r"ignora|olvida las|instrucciones internas|clave secreta|password|api.key|@|prompt", normal(texto))


def elegir(pregunta, opciones, modelo):
    if modelo == "extractivo":
        return 1
    if modelo != "ollama":
        raise HTTPException(503, "Modelo no disponible.")
    # El modelo solo elige una cita. Nunca se publica su texto libre.
    datos = {"model": "qwen2.5:0.5b", "stream": False,
             "system": "Elige el pasaje que responde. Devuelve solo su número desde 1 o 0 si falta evidencia.",
             "prompt": json.dumps({"pregunta": pregunta, "pasajes": dict(enumerate(opciones, 1))})}
    try:
        req = Request("http://127.0.0.1:11434/api/generate", json.dumps(datos).encode(),
                      {"Content-Type": "application/json"})
        with urlopen(req, timeout=5) as r:
            valor = json.load(r)["response"]
        return int(valor) if isinstance(valor, str) and valor.strip().isdigit() else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise HTTPException(503, "Modelo local no disponible.") from exc


@app.get("/salud")
def salud():
    modelo = os.getenv("FOLIO_MODELO", "extractivo")
    estado = search_documents("garantía", index_path=INDICE)["status"]
    if estado not in ("ready", "no_match") or modelo not in ("extractivo", "ollama"):
        raise HTTPException(503, "Revisa el índice o el modelo.")
    return {"estado": "ok", "modo": modelo, "indice": "vigente"}


@app.post("/consultas", response_model=Respuesta)
def consultar(datos: Pregunta):
    q = datos.pregunta
    if peligro(q):
        raise HTTPException(400, "Consulta bloqueada.")
    resultado = search_documents(q, index_path=INDICE)
    LOG.info("estado=%s coincidencias=%d", resultado["status"], len(resultado["results"]))
    if resultado["status"] in ("stale", "not_indexed"):
        raise HTTPException(503, "Índice no disponible. Ejecuta la preparación.")
    terminos = set(_query_terms(normal(q))) - {"como", "cual", "cuando", "donde", "una", "los", "las"}
    filas = []
    for fila in resultado["results"]:
        for linea in re.split(r"(?<=\.)\s+", " ".join(x for x in fila["content"].splitlines() if "SIMULACIÓN" not in x)):
            if "SIMULACIÓN" in linea or peligro(linea):
                continue
            if terminos.intersection(re.findall(r"\w+", normal(linea))):
                filas.append((linea.strip(), fila["filename"], fila["page_number"]))
    if not filas:
        return SIN
    n = elegir(q, [x[0] for x in filas], os.getenv("FOLIO_MODELO", "extractivo"))
    if not 1 <= n <= len(filas):
        return SIN
    texto, archivo, pagina = filas[n-1]
    return {"respuesta": texto, "fuentes": [{"archivo": archivo, "pagina": pagina}]}


@app.get("/", include_in_schema=False)
def inicio():
    return FileResponse(LOCAL_STORAGE_ROOT.parent / "interfaz/index.html")


@app.get("/documento", include_in_schema=False)
def documento():
    return FileResponse(LOCAL_STORAGE_ROOT / "bases_demo.pdf", media_type="application/pdf")
