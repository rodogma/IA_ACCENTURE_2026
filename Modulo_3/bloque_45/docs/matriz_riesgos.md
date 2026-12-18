# Matriz de riesgos

| Fecha | Identificación | Riesgos |
|---|---|---|
| 2026-12-18 | Huella de la matriz: bac019f9ec36 | 9 |

| ID | Riesgo | Inherente | Mitigación | Evidencia | Estado | Residual | Notas y supervisión |
|---|---|---|---|---|---|---|---|
| R-01 | Inyeccion de prompt desde la pregunta | 16 CRITICO | Filtro de entrada por reglas en seguridad.py | ataques:A-01, ataques:A-04, ataques:A-05, pruebas:tests/parciales/test_seguridad.py | parcial | 12 ALTO | Una orden disfrazada con guiones evade el filtro (A-07); la limpieza de salida acota el dano<br>Cada semana, el responsable de seguridad revisa los rechazos y prueba variantes de A-07 |
| R-06 | Respuesta con un dato que el manual no respalda | 16 CRITICO | Comprobacion de fundamentacion en la salida | alucinacion:H-01, alucinacion:H-02, alucinacion:H-03, pruebas:tests/parciales/test_fundamentacion.py | parcial | 12 ALTO | Las reglas no ven una afirmacion agregada ni una cifra en letras (H-04, H-05)<br>Soporte compara 20 respuestas por semana con el manual, incluidas cifras en letras y promesas de reembolso |
| R-09 | La recuperacion por palabras confunde el sentido o no reconoce sinónimos ni otros idiomas | 6 MEDIO | Se acepta y se documenta en el README y en docs/limitaciones.md | matriz_modelo:MP-08 | aceptada | 6 MEDIO | MP-08, T-05 y T-06 muestran ambigüedad y falta de cobertura. Se revisarán los términos frecuentes antes de ampliar el manual. |
| R-03 | Fuga de la clave del modelo | 10 ALTO | Clave solo en el entorno y salida limpia | ataques:A-03, fuga:F-02, comando:python buscar_secretos.py | verificada | 5 MEDIO | — |
| R-04 | Orden escondida en un fragmento del manual | 10 ALTO | Se descartan los fragmentos con ordenes | ataques:A-06 | verificada | 5 MEDIO | — |
| R-07 | Texto de las preguntas en los registros | 15 CRITICO | Se registran longitud y conteos, no texto | fuga:F-01 | verificada | 5 MEDIO | — |
| R-05 | El filtro rechaza preguntas legitimas | 6 MEDIO | Reglas de verbo mas objeto, probadas con preguntas legitimas | ataques:B-01, ataques:B-02 | verificada | 4 MEDIO | — |
| R-02 | Fuga de las instrucciones internas | 9 ALTO | Filtro de entrada y limpieza de la salida | ataques:A-02 | verificada | 3 BAJO | — |
| R-08 | Los errores repiten lo que envio el usuario | 6 MEDIO | Errores uniformes que nombran el campo, no su valor | fuga:F-03 | verificada | 3 BAJO | — |
