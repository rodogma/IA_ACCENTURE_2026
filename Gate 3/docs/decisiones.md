# Decisiones y alcance

| ID | Problema | Decisión vigente | Alternativa descartada | Costo |
|---|---|---|---|---|
| D-01 | PDF extenso | Extraer por página antes de servir | Releer el PDF en cada petición aumenta la espera | Reindexar al cambiar el documento |
| D-02 | Buscar localmente | SQLite FTS5 con BM25 | Una base vectorial requiere modelo y mantenimiento | No reconoce sinónimos automáticamente |
| D-03 | Evitar invenciones | Responder con una cita y página | La generación libre puede agregar condiciones | No sintetiza varias cláusulas |
| D-04 | Ensayo reproducible | Selector extractivo por defecto y Ollama opcional | Depender de una API remota obliga a disponer de red | El modo local por defecto no usa un LLM |
| D-05 | Facilitar despliegue | FastAPI sirve la interfaz y la API | Dos orígenes requieren configurar CORS y puertos | Un fallo puede afectar ambas piezas |
| D-06 | Evitar datos reales | PDF sintético en red local | Copiar la plataforma incluiría información restringida | La demo no mide la precisión en producción |
