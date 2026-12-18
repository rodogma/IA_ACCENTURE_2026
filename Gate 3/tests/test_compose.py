import yaml
from pathlib import Path


def test_puertos():
    s = yaml.safe_load(Path("compose.yaml").read_text())["services"]
    assert s["api"]["ports"] == ["127.0.0.1:8000:8000"]
    assert s["sin_modelo"]["ports"] == ["127.0.0.1:8001:8000"]
    assert s["sin_modelo"]["environment"]["FOLIO_MODELO"] == "desactivado"
