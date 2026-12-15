from fastapi import FastAPI, Path

from servicio import logica
from servicio.esquemas import Consulta, EstadoEnvio, Respuesta, Salud

app = FastAPI(
    title="Asistente de soporte de la tienda",
    version="0.1.0",
    description="Consulta el manual de devoluciones y envíos y revisa pedidos simulados.",
)


@app.get("/salud", response_model=Salud, tags=["sistema"], summary="Comprobar disponibilidad")
def salud():
    """Confirma que la API puede atender solicitudes."""
    return Salud(estado="ok")


@app.post("/consultas", response_model=Respuesta, tags=["consultas"], summary="Consultar el manual")
def consultar(consulta: Consulta):
    """Devuelve la respuesta con sus fuentes. Si falta información, la lista queda vacía."""
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get("/envios/{pedido_id}", response_model=EstadoEnvio, tags=["envios"],
         summary="Consultar el estado de un envío")
def consultar_envio(pedido_id: str = Path(description="Número de pedido", examples=["PED-1001"])):
    """Busca el pedido en los datos simulados."""
    return EstadoEnvio(pedido_id=pedido_id, estado=logica.estado_envio(pedido_id))
