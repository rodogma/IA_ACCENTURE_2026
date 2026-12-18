from pathlib import Path
from tempfile import TemporaryDirectory
import pytest
from fastapi.testclient import TestClient
from servicio import main
from servicio.preparar import preparar


@pytest.fixture
def carpeta():
    with TemporaryDirectory() as tmp:
        yield Path(tmp)


@pytest.fixture
def cliente(carpeta, monkeypatch):
    preparar(carpeta)
    monkeypatch.setattr(main, "INDICE", carpeta / "demo.sqlite3")
    monkeypatch.setenv("FOLIO_MODELO", "extractivo")
    with TestClient(main.app) as c:
        yield c
