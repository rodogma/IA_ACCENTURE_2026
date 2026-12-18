from pathlib import Path


def test_indice_caduco(cliente, tmp_path):
    (tmp_path / "bases_demo.pdf").write_bytes(b"cambio")
    assert cliente.post("/consultas", json={"pregunta":"folio"}).status_code == 503


def test_riesgos():
    filas = [l for l in Path("docs/matriz_riesgos.md").read_text(encoding="utf8").splitlines() if l.startswith("| R-")]
    assert len(filas) >= 5
    for fila in filas:
        _, id_, riesgo, antes, medida, residual, prueba, limite, _ = fila.split("|")
        assert 0 < int(residual) <= int(antes) <= 25 and len(limite.strip()) > 12
        assert any("def "+prueba.strip()+"(" in f.read_text(encoding="utf8") for f in Path("tests").glob("test*.py"))
