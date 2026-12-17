# Bloque 43 · Detección de alucinaciones y mitigaciones

Desde esta carpeta, con un entorno virtual activo, ejecuta las pruebas con el modelo simulado. No necesitas Docker ni credenciales.

```bash
python -m pip install -r requirements-dev.txt
python verificar_mitigaciones.py
python verificar_riesgos.py
python -m pytest -q
```

La [matriz de riesgos](docs/matriz_riesgos.md) ordena los riesgos por probabilidad × impacto residual. Los puntajes son estimaciones. Las pruebas demuestran el comportamiento en los casos incluidos.

| Prueba | Resultado observado | Decisión |
|---|---|---|
| Sin filtro de fundamentación | H-01, H-02 y H-03 llegaron al usuario. El verificador dio 14 de 17. | Activar el filtro después de limpiar la salida y vaciar las fuentes al bloquear. |
| Con filtro | 17 de 17, incluidas tres limitaciones declaradas. | Mantener la supervisión de A-07, H-04 y H-05 según R-01 y R-06. |
| Detector desactivado en memoria | RIE-3 detectó las tres sondas sin protección. | Conservar la defensa. |
| Cambio temporal de probabilidad | RIE-6 detectó una huella distinta. | Regenerar el registro tras cada cambio aprobado. |
| [Matriz modelo](docs/matriz_modelo.md) | 8 de 9. MP-08 interpreta «envío una reclamación» como transporte de productos. | Aceptar R-09 en esta versión y revisar la recuperación por contexto antes de ampliar su uso. |

Para actualizar el [registro de alucinaciones](docs/registro_alucinaciones.md), ejecuta `python registrar_alucinaciones.py --escribir`. Tras ajustar riesgos, ejecuta `python riesgos.py --escribir` y repite `python verificar_riesgos.py`.
