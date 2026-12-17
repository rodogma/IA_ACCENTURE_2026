Fallo 1: 500 al consultar el manual
Sintoma: la interfaz y la API responden 500 error_interno.
Donde se rompio: empaquetar no cumplio con el modelo Respuesta.
Causa: el atributo fuentes estaba mal escrito.
Arreglo: corregir nombre del atributo.
Que lo evita: exigir() en la frontera y test_contratos.py.