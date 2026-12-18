# Riesgos y mitigaciones

Probabilidad e impacto se estiman entre 1 y 5. El puntaje es su producto. Se conserva el impacto y se reduce la probabilidad cuando existe un control probado. Son estimaciones de diseño para el corpus sintético.

| ID | Riesgo | Inicial | Mitigación | Residual | Prueba | Límite y seguimiento |
|---|---|---:|---|---:|---|---|
| R-01 | Cita irrelevante | 16 | Página verificable y abstención sin coincidencia | 12 | test_escenario | Una palabra común basta. El analista contrasta cada plazo con el PDF antes de usarlo. |
| R-02 | Orden maliciosa | 16 | Filtro de entrada y selección restringida | 12 | test_bloqueo | Los guiones pueden evadirlo. El responsable técnico revisa variantes semanalmente. |
| R-03 | Filtración | 15 | Corpus ficticio y respuesta sin rutas | 10 | test_no_rutas | Sin autenticación. El responsable revisa el corpus antes de cada demo. |
| R-04 | Modelo inventa una cita | 15 | Validar número y devolver solo texto recuperado | 5 | test_seleccion_local_con_doble | Una opción válida puede ser incorrecta. Confirmar la fuente. |
| R-05 | Índice desactualizado | 12 | Comparar firma y responder 503 | 4 | test_indice_caduco | La firma de archivo no sustituye una auditoría de versiones. |
| R-06 | Modelo caído | 9 | Error explícito al fallar el proveedor | 6 | test_sin_modelo | Se debe reintentar o reiniciar en modo extractivo. |
