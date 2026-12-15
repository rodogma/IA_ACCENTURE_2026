import logging
import unicodedata

registro = logging.getLogger("servicio.consultas")
registro.setLevel(logging.INFO)

MANUAL = [
    (("devol", "reembols"), "Tienes 30 días desde la compra para devolver el producto."),
    (("envio", "entrega"), "Los envíos tardan 5 días hábiles."),
]
PEDIDOS = {
    "PED-1001": "en tránsito, llega en 2 días hábiles",
    "PED-1002": "entregado",
}


def responder(pregunta: str) -> tuple[str, list[str]]:
    texto = unicodedata.normalize("NFD", pregunta.lower())
    texto = "".join(letra for letra in texto if not unicodedata.combining(letra))
    respuesta = "No encuentro esa información en el manual."
    fuentes = []
    for palabras, contenido in MANUAL:
        if any(palabra in texto for palabra in palabras):
            respuesta = contenido
            fuentes = ["manual.pdf"]
            break
    registro.info("longitud=%d fuentes=%d", len(pregunta), len(fuentes))
    return respuesta, fuentes


def estado_envio(pedido_id: str) -> str:
    return PEDIDOS.get(pedido_id, "sin informacion")
