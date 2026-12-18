from pathlib import Path
import re


def test_guia():
    texto = Path("README.md").read_text(encoding="utf8")
    for termino in ["python -m servicio.preparar", "python -m pytest -q", "FOLIO_MODELO", "--con-docker", "8000", "8001"]:
        assert termino in texto
    for f in re.findall(r"\]\((docs/[^)]+)\)", texto):
        if f != "docs/gate3.md":
            assert Path(f).exists(), f
