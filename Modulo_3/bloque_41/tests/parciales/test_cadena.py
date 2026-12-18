from servicio.cadena import ejecutar, SIN_INFORMACION


def test_consulta_con_respaldo():
    resultado = ejecutar("¿Cómo devolver un producto?")
    assert "30 dias" in resultado.respuesta
    assert resultado.fuentes == ["manual.pdf"]


def test_consulta_fuera_del_manual():
    resultado = ejecutar("¿Venden flores?")
    assert resultado.respuesta == SIN_INFORMACION
    assert resultado.fuentes == []


def test_acepta_un_modelo_inyectado():
    class ModeloLocal:
        def generar(self, prompt):
            assert "Pregunta: envio" in prompt
            return "Respuesta de prueba"

    resultado = ejecutar("envio", modelo=ModeloLocal())
    assert resultado.respuesta == "Respuesta de prueba"
    assert resultado.fuentes == ["manual.pdf"]
