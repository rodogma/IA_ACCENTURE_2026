import pytest
from ensayo_demo import PASOS
from pathlib import Path


@pytest.mark.parametrize("paso", PASOS[:6])
def test_escenario(cliente, paso):
    id_, _, q, codigo, texto, pagina = paso
    assert id_ in Path("docs/matriz_pruebas.md").read_text(encoding="utf8")
    r = cliente.post("/consultas", json={"pregunta": q}) if q else cliente.get("/salud")
    assert r.status_code == codigo and texto in r.text
    assert [f["pagina"] for f in r.json().get("fuentes", [])] == ([pagina] if pagina else [])
