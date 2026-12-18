from typing import Annotated
from fastapi import FastAPI, HTTPException, Path


from servicio.esquemas import Consulta, Respuesta, EstadoEnvio, ErrorRespuesta, CampoInvalido
from servicio.logica import consulta_pedido, responder
from servicio.errores import registrar
from servicio import config, respaldo
from fastapi.responses import JSONResponse


app = FastAPI(
    title="Asistente de soporte",
    version="0.1.0",
    description="Responde preguntas sobre devoluciones y envios.",
)

registrar(app)

ERRORES = {
    404: {
        "model": ErrorRespuesta,
        "description": "El recurso no existe.",
    },
    422: {"model": ErrorRespuesta, "description": "Entrada invalida."},
}

@app.get("/salud", responses={503: {"description": "Modelo no disponible"}})
def salud():
    datos = {
        "entorno": config.entorno(),
        "modelo": "configurado" if config.modelo_configurado() else "sin clave",
    }
    try:
        modelo = respaldo.elegir_modelo()
    except respaldo.ModeloNoDisponible as exc:
        return JSONResponse({**datos, "estado": "error", "modelo_activo": "ninguno",
                             "motivo": str(exc)}, status_code=503)
    return {**datos, "estado": "ok", "modelo_activo": modelo.nombre}


@app.get(
    "/envios/{pedido_id}",
    response_model=EstadoEnvio,
    tags=["envios"],
    summary="Consultar el estado de un envio",
    responses=ERRORES,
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


@app.post("/consultas", response_model=Respuesta, responses={
    422: ERRORES[422], 503: {"description": "Modelo no disponible", "model": ErrorRespuesta}
})
def consultar(consulta: Consulta):
    try:
        return responder(consulta.pregunta)
    except respaldo.ModeloNoDisponible as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
