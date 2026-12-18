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

[Describe con tus palabras qué ocurrió durante la ejecución y cualquier diferencia visible.]

## Qué no se probó

[Indica límites reales de esta corrida: integraciones externas, datos o condiciones que no se ejercitaron.]

## Siguiente paso

[Anota una acción concreta basada en los resultados obtenidos.]
