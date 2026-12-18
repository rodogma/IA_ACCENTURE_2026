import json
import re
from pathlib import Path


def test_contrato(cliente):
    texto = Path("docs/api.md").read_text(encoding="utf8")
    cuerpo, ejemplo = map(json.loads, re.findall(r"```json\n(.*?)\n```", texto))
    assert cliente.post("/consultas", json=cuerpo).json() == ejemplo
    assert all(ruta in texto for ruta in cliente.get("/openapi.json").json()["paths"])
