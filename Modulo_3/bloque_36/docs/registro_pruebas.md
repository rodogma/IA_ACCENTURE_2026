# Registro de pruebas de la API

- Fecha: 2026-12-15
- Servicio probado: Asistente de soporte en http://127.0.0.1:18336 (cliente: httpx2)
- Resultado: 18 de 18 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | consulta con respuesta en el manual | `POST /consultas {"pregunta": "Cual es el plazo para devo...` | 200 | 200 | PASA |
| V-02 | consulta que el manual no cubre | `POST /consultas {"pregunta": "Venden gift cards?"}` | 200 | 200 | PASA |
| V-03 | estado de un pedido existente | `GET /consultar-envio/PED-1001` | 200 | 200 | PASA |
| V-04 | comprobacion de salud | `GET /salud` | 200 | 200 | PASA |
| V-05 | segundo pedido ya entregado | `GET /consultar-envio/PED-1002` | 200 | 200 | PASA |
| V-06 | plazo de devolución en mayúsculas con espacios | `POST /consultas {"pregunta": "  DEVOLVER  "}` | 200 | 200 | PASA |
| I-01 | falta el campo pregunta | `POST /consultas {}` | 422 | 422 | PASA |
| I-02 | pregunta vacia | `POST /consultas {"pregunta": ""}` | 422 | 422 | PASA |
| I-03 | pregunta solo con espacios | `POST /consultas {"pregunta": "   "}` | 422 | 422 | PASA |
| I-04 | pregunta de 600 caracteres | `POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaa...` | 422 | 422 | PASA |
| I-05 | pregunta con tipo incorrecto | `POST /consultas {"pregunta": 123}` | 422 | 422 | PASA |
| I-06 | cuerpo que no es JSON valido | `POST /consultas {"pregunta": ` | 422 | 422 | PASA |
| I-07 | identificador de pedido mal formado | `GET /consultar-envio/ABC` | 422 | 422 | PASA |
| I-08 | pedido que no existe | `GET /consultar-envio/PED-9999` | 404 | 404 | PASA |
| I-09 | metodo no permitido | `GET /consultas` | 405 | 405 | PASA |
| I-10 | ruta que no existe | `GET /ruta-inexistente` | 404 | 404 | PASA |
| I-11 | salud solo admite GET | `POST /salud` | 405 | 405 | PASA |
| I-12 | dos letras tras quitar espacios | `POST /consultas {"pregunta": "  ab  "}` | 422 | 422 | PASA |
