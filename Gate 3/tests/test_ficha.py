from pathlib import Path


def test_objetivo():
    guia = Path("README.md").read_text(encoding="utf8")
    for termino in ("correspondencia", "dos segundos", "página", "PyMuPDF","SQLite","FastAPI"):
        assert termino in guia
