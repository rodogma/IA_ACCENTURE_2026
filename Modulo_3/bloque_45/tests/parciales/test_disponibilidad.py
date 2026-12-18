from fastapi.testclient import TestClient

from servicio.main import app


def test_modelo_real_sin_clave_y_respaldo_explicito(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("PERMITIR_RESPALDO", "0")
    consulta = {"pregunta": "¿Cuándo puedo devolver un producto?"}
    with TestClient(app) as cliente:
        salud = cliente.get("/salud")
        assert salud.status_code == 503
        assert salud.json()["modelo_activo"] == "ninguno"
        assert cliente.post("/consultas", json=consulta).status_code == 503
        monkeypatch.setenv("PERMITIR_RESPALDO", "1")
        assert cliente.get("/salud").json()["modelo_activo"] == "respaldo"
        assert cliente.post("/consultas", json=consulta).status_code == 200
