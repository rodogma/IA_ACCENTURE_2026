# Bitácora de ajustes

El 17 de diciembre de 2026 se ejecutaron 16 escenarios por HTTP desde la interfaz (8080) hasta la API (8000) y la cadena simulada. Se usaron dos procesos Uvicorn locales en Windows, reiniciados tras cada cambio. La ejecución final en Docker Compose desde Codespaces confirmó 16 de 16 en dos corridas iguales y 5 de 5 comprobaciones.

Se conservaron los 14 escenarios iniciales y se añadieron E-15 y E-16 antes de medir. Las dos corridas iniciales coincidieron en 14 de 16. El diagnóstico de E-07 recuperó dos fragmentos y generó únicamente el plazo de devolución. El de E-15 recuperó cero fragmentos. E-16 sirve de control para evitar confundir una consulta laboral con una devolución.

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | E-07 omitía el plazo de envío | Configuración del prompt | Solicitar todo el contexto al modelo simulado | 14 de 16 | 15 de 16 | conservar |
| 2 | E-15 no reconocía el reintegro de una compra | Componente recuperar | Tratar reintegro como reembolso si se menciona compra, pedido o producto | 15 de 16 | 16 de 16 | conservar |

## Evidencia

- La prueba test_instruccion_pide_todos_los_fragmentos falló antes del primer cambio. Después pasaron 37 pruebas y solo E-15 siguió fallando en ambas corridas.
- La prueba test_reintegro_solo_en_contexto_de_compra falló antes del segundo cambio. Después pasaron 38 pruebas y E-16 siguió fuera de alcance.
- Las dos ejecuciones por la interfaz y las dos directas a la API coincidieron en 16 de 16. Se compararon los identificadores, estados HTTP y motivos de fallo, sin los tiempos.

El [borrador previo](bitacora_previa.md) usaba conjuntos de 12 y 14 escenarios. Se mantiene como antecedente separado de las mediciones de esta tabla.
