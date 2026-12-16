PEDIDOS = {
    "PED-1001": "en transito, llega en 2 dias habiles",
    "PED-1002": "entregado",
}

def consulta_pedido(pedido_id: str):
    return PEDIDOS.get(pedido_id)


def responder(pregunta: str):
    if "devol" in pregunta.lower():
        return {
            "respuesta": "Tienes 30 dias desde la compra para devolver.",
            "fuentes": ["manual.pdf"],
        }
    return {
        "respuesta": "No encuentro esa informacion en el manual.",
        "fuentes": [],
    }
