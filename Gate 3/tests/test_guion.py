from ensayo_demo import tiempo


def test_exceso_de_tiempo():
    assert tiempo(120) > 120
    assert tiempo(1) < 120
