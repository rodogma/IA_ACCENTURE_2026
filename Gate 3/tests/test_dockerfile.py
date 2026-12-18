from pathlib import Path


def test_imagen():
    texto = Path("Dockerfile").read_text()
    for regla in ("USER folio", "HEALTHCHECK", "0.0.0.0", "servicio.preparar", "COPY servicio/"):
        assert regla in texto
    assert ".env" in Path(".dockerignore").read_text()
