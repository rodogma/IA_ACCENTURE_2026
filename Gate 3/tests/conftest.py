import pytest
from fastapi.testclient import TestClient
from servicio import main
from servicio.preparar import preparar


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    preparar(tmp_path)
    monkeypatch.setattr(main, "INDICE", tmp_path / "demo.sqlite3")
    monkeypatch.setenv("FOLIO_MODELO", "extractivo")
    with TestClient(main.app) as c:
        yield c
