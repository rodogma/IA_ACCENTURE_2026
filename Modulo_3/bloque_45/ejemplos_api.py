"""Ejemplos que ilustran la API. Se ejecutan al generar docs/api.md.

Cada ejemplo es una peticion real: la respuesta que aparece en la
documentacion es la que el servicio devuelve, no una que se escribio
a mano.
"""

EJEMPLOS = [
    {
        "id": "E-01",
        "titulo": "El servicio esta listo",
        "metodo": "GET",
        "ruta": "/salud",
    },
    {
        "id": "E-02",
        "titulo": "Una pregunta que el manual responde",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Cual es el plazo para devolver?"},
    },
    {
        "id": "E-03",
        "titulo": "Una pregunta que el manual no cubre",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Venden gift cards?"},
    },
    {
        "id": "E-04",
        "titulo": "Falta el campo pregunta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"question": "plazo para devolver"},
    },
    {
        "id": "E-05",
        "titulo": "Un pedido que existe",
        "metodo": "GET",
        "ruta": "/envios/PED-1001",
    },
    {
        "id": "E-06",
        "titulo": "Un pedido que no existe",
        "metodo": "GET",
        "ruta": "/envios/PED-9999",
    },
    {
        "id": "E-07",
        "titulo": "Un identificador mal formado",
        "metodo": "GET",
        "ruta": "/envios/1001",
    },
    {
        "id": "E-08",
        "titulo": "El servicio pide un modelo que no esta disponible",
        "metodo": "GET",
        "ruta": "/salud",
        "entorno": {"MODELO": "real", "GEMINI_API_KEY": None},
    },
    {
        "id": "E-09",
        "titulo": "Una consulta cuando el modelo no esta disponible",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Cual es el plazo para devolver?"},
        "entorno": {"MODELO": "real", "GEMINI_API_KEY": None},
    },
]
# Que significa cada campo de la respuesta de /salud.
SALUD_CAMPOS = {
    "estado": "ok si hay un modelo que pueda responder; error si no.",
    "modelo_activo": "Modelo que atiende ahora: simulado, real o "
    "respaldo. Con estado error, ninguno.",
    "entorno": "Valor de ENTORNO: desarrollo o produccion.",
    "modelo": "configurado si hay GEMINI_API_KEY; sin clave si no.",
    "motivo": "Solo con estado error: por que no hay modelo.",
}
