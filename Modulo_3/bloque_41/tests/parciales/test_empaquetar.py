from servicio.cadena import empaquetar


def test_devolucion_trae_el_fragmento_de_devoluciones():
    respuesta = empaquetar("Tienes 30 dias desde la compra para devolver.",
                           [{"fuente": "manual.pdf", "texto": "Tienes 30 dias desde la compra para devolver."}])
    assert respuesta.respuesta == "Tienes 30 dias desde la compra para devolver."
    assert respuesta.fuentes == ["manual.pdf"]


def test_no_repite_fuentes_y_conserva_orden():
    fragmentos = [{"fuente": nombre} for nombre in ("b", "a", "b")]
    assert empaquetar("dato", fragmentos).fuentes == ["b", "a"]


def test_sin_fragmentos_no_hay_fuentes():
    assert empaquetar("Sin datos", []).fuentes == []


def test_contrato_respuesta_serializable():
    for fragmentos in ([], [{"fuente": "doc", "texto": "interno"}]):
        datos = empaquetar("resultado", fragmentos).model_dump()
        assert set(datos) == {"respuesta", "fuentes"}
        assert isinstance(datos["respuesta"], str)
        assert isinstance(datos["fuentes"], list)
        assert all(isinstance(f, str) for f in datos["fuentes"])
