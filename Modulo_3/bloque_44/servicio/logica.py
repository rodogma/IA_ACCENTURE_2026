from servicio import cadena, respaldo

PEDIDOS = {
    "PED-1001": "en transito, llega en 2 dias habiles",
    "PED-1002": "entregado",
}

def consulta_pedido(pedido_id: str):
    return PEDIDOS.get(pedido_id)


def responder(pregunta: str):
    return cadena.ejecutar(pregunta, modelo=respaldo.elegir_modelo())
