from servicio.cadena import empaquetar


def test_devolucion_trae_el_fragmento_de_devoluciones():
    respuesta = empaquetar("Tienes 30 dias desde la compra para devolver.",
                           [{"fuente": "manual.pdf", "texto": "Tienes 30 dias desde la compra para devolver."}])
    assert respuesta.respuesta == "Tienes 30 dias desde la compra para devolver."
    assert respuesta.fuentes == ["manual.pdf"]
