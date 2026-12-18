from pathlib import Path


def test_instrucciones(cliente):
    guia = Path("docs/transferencia.md").read_text(encoding="utf8")
    assert "90 días" in guia and "Sin evidencia" in guia
    for q, esperado in [("garantía", "90 días"), ("vacaciones", "Sin evidencia")]:
        assert esperado in cliente.post("/consultas", json={"pregunta":q}).text
