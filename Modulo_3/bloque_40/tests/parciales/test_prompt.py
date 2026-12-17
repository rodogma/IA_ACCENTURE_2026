from servicio.cadena import construir_prompt


def test_incluye_pregunta_y_contexto():
    prompt = construir_prompt("¿Cuándo llega?", [{"texto": "El martes."}])
    assert "Contexto:\n- El martes." in prompt
    assert prompt.endswith("Pregunta: ¿Cuándo llega?")


def test_varios_fragmentos_en_orden():
    prompt = construir_prompt("¿Cómo?", [{"texto": "Uno"}, {"texto": "Dos"}])
    assert "- Uno\n- Dos" in prompt


def test_sin_fragmentos_deja_el_contexto_vacio():
    assert "Contexto:\n\nPregunta: Hola" in construir_prompt("Hola", [])


def test_contrato_separa_contexto_y_pregunta():
    for fragmentos in ([], [{"texto": "dato", "fuente": "privada"}]):
        prompt = construir_prompt("consulta", fragmentos)
        assert isinstance(prompt, str)
        assert prompt.index("Contexto:\n") < prompt.index("\nPregunta:")
        assert "privada" not in prompt


def test_instruccion_pide_todos_los_fragmentos():
    prompt = construir_prompt("Ambos", [{"texto": "A"}, {"texto": "B"}])
    assert "todo el contexto" in prompt.partition("Contexto:")[0]
