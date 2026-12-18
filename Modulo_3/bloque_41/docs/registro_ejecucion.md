<!-- INICIO AUTO: registrar_ejecucion.py -->
## Evidencia automática

- Fecha local: `2026-12-18T16:13:09+00:00`
- Commit evaluado: `91d6ade67be044de93731b19ea1f82746dc40609` (rama `main`)
- Escenarios end-to-end: **16 de 16** por la interfaz.
- Pruebas parciales: **38 aprobadas**, **0 fallidas**.
- Salud del stack: **PASA**.
- .env rastreado por Git: **no**.
- Archivos con patrón de secreto: **0**.
- Evaluación automática: **PASA**.

### Estado de contenedores

| Servicio | Estado | Salud |
|---|---|---|
| api | running | healthy |
| interfaz | running | healthy |

### Componentes y tipo de evidencia

| Componente | Clasificación | Evidencia |
|---|---|---|
| API FastAPI y validación | Real | Servicio `servicio.main` empaquetado en Docker |
| Interfaz HTTP | Real | Servicio `interfaz.main` empaquetado en Docker |
| Recuperación de evidencia | Simulada | Fragmentos locales definidos en `servicio/cadena.py` |
| Modelo generativo | Simulado | `ModeloSimulado`; no realiza llamadas a Gemini ni requiere clave |
| Manual y pedidos | Simulados | Datos de ejemplo del proyecto |
| Respaldo alternativo | No usado | No se activó ruta de respaldo en esta implementación |

### Escenarios ejecutados

| ID | Categoría | HTTP | Resultado |
|---|---|---:|---|
| E-01 | frecuente | 200 | PASA |
| E-02 | frecuente | 200 | PASA |
| E-03 | variante | 200 | PASA |
| E-04 | variante | 200 | PASA |
| E-05 | variante | 200 | PASA |
| E-06 | variante | 200 | PASA |
| E-07 | compuesta | 200 | PASA |
| E-08 | fuera de alcance | 200 | PASA |
| E-09 | fuera de alcance | 200 | PASA |
| E-10 | sin mezcla | 200 | PASA |
| E-11 | error esperado | 422 | PASA |
| E-12 | error esperado | 422 | PASA |
| E-13 | control | 200 | PASA |
| E-14 | control | 200 | PASA |
| E-15 | variante | 200 | PASA |
| E-16 | control | 200 | PASA |

### Pruebas parciales

```text
......................................                                   [100%]
38 passed in 0.15s
```

<!-- FIN AUTO: registrar_ejecucion.py -->

## Qué se observó

Compose levantó los dos servicios y ambos quedaron saludables. Las dos corridas dieron el mismo resultado: 16 de 16 escenarios aprobados; las entradas inválidas devolvieron HTTP 422. También pasaron las 38 pruebas parciales.

## Qué no se probó

No se conectó Gemini ni se usó un manual o información de pedidos reales. El modelo, los fragmentos de evidencia y los datos de ejemplo son simulados, por lo que esta ejecución no valida respuestas de un proveedor externo.

## Siguiente paso

Conservar este registro como línea base. Si se cambia el servicio o se agregan fuentes de datos, reconstruir Compose, repetir las dos corridas y las pruebas, y volver a validar el registro antes de publicar.
