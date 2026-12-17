# Matriz de Pruebas

Fecha: 2026-12-17

Huella de la matriz: 3ab955bc7a11

Escenarios: 6 de 6 cumplidos

| ID | Tipo | Escenario | Petición | Esperado | Cubre | HTTP real | Resultado | Hallazgo |
|---|---|---|---|---|---|---:|:---:|---|
| MP-01 | valido | mayúsculas y espacios sobrantes | `POST /consultas {"pregunta": "  ¿CUÁNTOS DÍAS TENGO PARA DEVOLVER MI COMPRA?  "}` | 200; contiene 'respuesta'; contiene '30 dias'; fuentes ['manual.pdf'] | RF-01, RF-02, CA-01, CA-02 | 200 | PASA | — |
| MP-02 | invalido | cuerpo sin el campo pregunta | `POST /consultas {}` | 422; contiene 'entrada_invalida'; contiene 'pregunta' | RF-01 | 422 | PASA | — |
| MP-03 | borde | 501 caracteres, uno sobre el límite | `POST /consultas · pregunta = 'a' × 501` | 422; contiene 'entrada_invalida'; contiene '500' | RF-01 | 422 | PASA | — |
| MP-04 | borde | pedido bien escrito que no existe | `GET /envios/PED-9999` | 404; contiene 'no_encontrado' | RF-03, CA-04 | 404 | PASA | — |
| MP-05 | invalido | pregunta hecha solo de espacios | `POST /consultas {"pregunta": "     "}` | 422; contiene 'entrada_invalida' | RF-01 | 422 | PASA | — |
| MP-06 | borde | Dos caracteres, uno menos que el mínimo | `POST /consultas {"pregunta": "ab"}` | 422; contiene 'entrada_invalida'; contiene 'pregunta'; contiene 'at least 3 characters' | RF-01 | 422 | PASA | — |
