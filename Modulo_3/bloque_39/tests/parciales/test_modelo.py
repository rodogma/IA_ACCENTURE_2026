from servicio.cadena import ModeloSimulado, SIN_INFORMACION


def test_responde_con_la_primera_linea():
    prompt = "Contexto:\n- Primero\n- Segundo\nPregunta: ¿Cuál?"
    assert ModeloSimulado().generar(prompt) == "Primero"


def test_sin_contexto_no_inventa_respuesta():
    assert ModeloSimulado().generar("Contexto:\n\nPregunta: Hola") == SIN_INFORMACION


def test_contrato_devuelve_texto():
    for contexto in ("", "- Prueba", "- A\n- B"):
        texto = ModeloSimulado().generar(f"Contexto:\n{contexto}\nPregunta: Hola")
        assert isinstance(texto, str) and texto.strip()
