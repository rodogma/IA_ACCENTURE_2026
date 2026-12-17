# Bloque 42 · Matriz de pruebas del asistente de soporte

La [matriz ejecutada](docs/matriz_pruebas.md) cubre los tres requisitos imprescindibles de la [ficha de soporte](docs/ficha_diseno_funcional.md). La matriz modelo de la lección se conserva por separado.

## Repetir la ejecución

Desde Modulo_3/bloque_42, con Python 3.14 y un entorno virtual activo, instala las dependencias una vez. Las pruebas por defecto usan FastAPI en memoria, sin Docker ni claves.

```sh
python -m pip install -r requirements-dev.txt
python ejecutar_matriz.py --escribir
python verificar_matriz.py
python -m pytest tests/parciales/test_matriz.py -q
```

Para inspeccionar el pedido inexistente usa `python mirar.py GET /envios/PED-9999`. Para ejecutar el ejemplo usa `python ejecutar_matriz.py --matriz matriz_modelo`. Con un servidor activo puedes añadir `--url http://127.0.0.1:8000`.

## Pruebas de sensibilidad

El 17 de diciembre de 2026 pasaron los cuatro escenarios iniciales de representación, ausencia de campo, longitud máxima e identificador sin registro. Se modificó una regla por vez en copias temporales de `servicio/esquemas.py`. Las huellas SHA-256 del servicio original se mantuvieron intactas.

| Defecto introducido | Casos que pasaron al inicio | Casos que pasaron al final | Detección |
|---|---|---|---|
| Subir max_length de 500 a 501 | 3/4 | 5/6 | MP-03 recibió 200 en vez de 422 |
| Desactivar str_strip_whitespace | 4/4 | 5/6 | Se añadió MP-05 para rechazar cinco espacios |
| Bajar min_length de 3 a 2 | 4/4 | 5/6 | Se añadió MP-06 para rechazar una pregunta de dos caracteres |

Al añadir una exclusión a MP-01 en una copia, MAT-4 rechazó la huella anterior (5/6). Tras regenerar el registro de esa copia, el verificador volvió a 6/6. La matriz original pasó con las conexiones externas bloqueadas en el proceso de prueba. Se permitió el bucle local de Windows.

## Salida del verificador

```text
PASA  MAT-1 estructura -> 6 escenarios, los tres tipos
PASA  MAT-2 esperado claro -> estado y contenido en cada esperado
PASA  MAT-3 trazabilidad -> 6 códigos, con los imprescindibles
PASA  MAT-4 registro vigente -> registro de la matriz 3ab955bc7a11
PASA  MAT-5 fallas clasificadas -> ninguna falla
PASA  MAT-6 sin errores 5xx -> ningun escenario provoca un 5xx

6 de 6 comprobaciones cumplidas
```
