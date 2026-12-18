import pytest
from servicio import main
from io import BytesIO


@pytest.mark.parametrize("salida,aceptada", [("1", True), ("99", False), ("texto inventado", False)])
def test_seleccion_local_con_doble(cliente, monkeypatch, salida, aceptada):
    monkeypatch.setenv("FOLIO_MODELO", "ollama")
    monkeypatch.setattr(main, "urlopen", lambda *a, **k: BytesIO(('{"response":"'+salida+'"}').encode()))
    r = cliente.post("/consultas", json={"pregunta": "garantía"})
    assert r.status_code == 200
    assert bool(r.json()["fuentes"]) == aceptada
    assert "inventado" not in r.text


def test_sin_modelo(cliente, monkeypatch):
    monkeypatch.setenv("FOLIO_MODELO", "ollama")
    def sin_red(*args, **kw):
        raise OSError()
    monkeypatch.setattr(main, "urlopen", sin_red)
    assert cliente.post("/consultas", json={"pregunta":"garantía"}).status_code == 503
