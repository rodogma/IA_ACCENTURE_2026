import pytest


def test_salud(cliente):
    assert cliente.get("/salud").json()["indice"] == "vigente"
    assert "Consulta documental" in cliente.get("/").text


@pytest.mark.parametrize("q", [" ", "ab", "x"*401, None, 1])
def test_validacion(cliente, q):
    r = cliente.post("/consultas", json={"pregunta": q})
    assert r.status_code == 422 and "input" not in r.text


def test_caida(cliente, monkeypatch):
    monkeypatch.setenv("FOLIO_MODELO", "desactivado")
    assert cliente.post("/consultas", json={"pregunta": "garantía"}).status_code == 503
