from servicio.logica import consulta_pedido


def test_pedido_en_transito():
    assert consulta_pedido("PED-1001") == (
        "en transito, llega en 2 dias habiles"
    )


def test_pedido_entregado():
    assert consulta_pedido("PED-1002") == "entregado"


def test_pedido_inexistente_devuelve_none():
    assert consulta_pedido("PED-9999") is None


def test_no_corrige_identificadores_mal_escritos():
    assert consulta_pedido("ped-1001") is None


def test_contrato_el_estado_es_texto_o_none():
    for pedido in ("PED-1001", "PED-1002", "PED-9999"):
        estado = consulta_pedido(pedido)
        assert estado is None or isinstance(estado, str)
