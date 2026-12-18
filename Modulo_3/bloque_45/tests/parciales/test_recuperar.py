from servicio.cadena import recuperar


def test_devolucion_trae_el_fragmento_de_devoluciones():
    fragmentos = recuperar("Cual es el plazo para devolver?")
    textos = [f["texto"] for f in fragmentos]
    assert textos == ["Tienes 30 dias desde la compra para devolver."]


def test_envio_trae_el_fragmento_de_envios():
    fragmentos = recuperar("Cuanto tarda el envio?")
    assert [f["texto"] for f in fragmentos] == [
        "Los envios tardan 5 dias habiles."
    ]


def test_pregunta_fuera_del_manual_no_trae_nada():
    assert recuperar("Venden gift cards?") == []


def test_no_distingue_mayusculas():
    assert recuperar("DEVOLVER") == recuperar("devolver")


def test_contrato_cada_fragmento_tiene_fuente_y_texto():
    for pregunta in ("devolver", "envio", "devolver el envio"):
        for fragmento in recuperar(pregunta):
            assert set(fragmento) == {"fuente", "texto"}
            assert all(isinstance(v, str) for v in fragmento.values())

def test_tilde_como_signo_suelto_se_trata_como_tilde():
    suelta = "Cuanto tarda el envi\u0301o?"
    unida = "Cuanto tarda el env\u00edo?"
    assert recuperar(suelta) == recuperar(unida) != []


def test_limitacion_lim_02_otro_idioma_y_sinonimos():
    """Documenta lo que no hace: ver LIM-02 en docs/limitaciones.md."""
    assert recuperar("return policy") == []
    assert recuperar("Cuanto tarda mi pedido?") == []
