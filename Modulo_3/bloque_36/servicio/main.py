from typing import Annotated
from fastapi import FastAPI, HTTPException, Path

from .esquemas import Consulta, Respuesta, EstadoEnvio, ErrorRespuesta
from .logica import consulta_pedido, responder
from .errores import registrar


app = FastAPI(
    title="Asistente de soporte",
    version="0.1.0",
    description="Responde preguntas sobre devoluciones y envios.",
)

registrar(app)

ERRORES = {
    405: {"model": ErrorRespuesta, "description": "Método no permitido."},
    500: {"model": ErrorRespuesta, "description": "Error interno."},
}
ENTRADA = {
    **ERRORES,
    422: {"model": ErrorRespuesta, "description": "Entrada inválida."},
}


@app.get("/salud", responses=ERRORES, tags=["salud"], summary="Comprobacion de salud")
def salud():
    return {"estado": "ok"}


@app.get(
    "/consultar-envio/{pedido_id}",
    response_model=EstadoEnvio,
    tags=["envios"],
    summary="Consultar el estado de un envio",
    responses={
        **ENTRADA,
        404: {"model": ErrorRespuesta, "description": "Pedido no encontrado."},
    },
)
def consultar_envio(
    pedido_id: Annotated[
        str,
        Path(
            pattern=r"^PED-\d{4}$",
            description="Identificador con formato PED-0000.",
            examples=["PED-1001"],
        ),
    ],
):
    estado = consulta_pedido(pedido_id)

    if estado is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return {"pedido_id": pedido_id, "estado": estado}


@app.post("/consultas", response_model=Respuesta, responses=ENTRADA)
def consultar(consulta: Consulta):
    return Respuesta(**responder(consulta.pregunta))
