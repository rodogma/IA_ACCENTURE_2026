"""Matriz del asistente de soporte. Expectativas definidas antes de ejecutar."""

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "mayúsculas y espacios sobrantes",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "  ¿CUÁNTOS DÍAS TENGO PARA DEVOLVER MI COMPRA?  "},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["respuesta", "30 dias"],
            "fuentes": ["manual.pdf"],
        },
        "cubre": ["RF-01", "RF-02", "CA-01", "CA-02"],
    },
    {
        "id": "MP-02",
        "tipo": "invalido",
        "escenario": "cuerpo sin el campo pregunta",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida", "pregunta"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-03",
        "tipo": "borde",
        "escenario": "501 caracteres, uno sobre el límite",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "a" * 501},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida", "500"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-04",
        "tipo": "borde",
        "escenario": "pedido bien escrito que no existe",
        "peticion": {"metodo": "GET", "ruta": "/envios/PED-9999"},
        "esperado": {"estado": 404, "contiene": ["no_encontrado"]},
        "cubre": ["RF-03", "CA-04"],
    },
    {
        "id": "MP-05",
        "tipo": "invalido",
        "escenario": "pregunta hecha solo de espacios",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "     "},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-06",
        "tipo": "borde",
        "escenario": "Dos caracteres, uno menos que el mínimo",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "ab"},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida", "pregunta", "at least 3 characters"]},
        "cubre": ["RF-01"],
    },
]
