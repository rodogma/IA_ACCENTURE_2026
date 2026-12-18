# Evidencias del Bloque 45

Se utilizaron las observaciones de referencia incluidas en transferencia.py. La lectura independiente del inventario queda pendiente.

## Fallos provocados sobre copias

| Cambio temporal | Diagnóstico |
|---|---|
| DEC-1 · Quitar el costo de D-03 | D-03: faltan ['Costo'] |
| DEC-2 · Acortar las alternativas de D-06 | D-03: Costo demasiado corto; D-06: Alternativas descartadas demasiado corto |
| DEC-4 · Omitir LIM-03 | ataques:A-07 se declara y no esta registrada |

Antes de actualizar R-09, DEC-5 indicó que faltaban T-05 y T-06. El riesgo solo incluía MP-08. La matriz actual cubre los tres orígenes.

## python verificar_decisiones.py

```text
PASA  DEC-1 decisiones -> 6 decisiones con sus cinco campos
PASA  DEC-2 costos reales -> cada decision dice que descarto y que
      cuesta
PASA  DEC-3 README cita -> el README cita 6 decisiones y enlaza los
      dos documentos
PASA  DEC-4 limitaciones -> 6 origenes declarados, todos en 5
      limitaciones
PASA  DEC-5 limitaciones utiles -> cada limitacion dice efecto,
      decision y riesgo
PASA  DEC-6 README las lista -> el README menciona las 5 limitaciones
PASA  DEC-7 transferencia -> lo que hallo la prueba esta en
      limitaciones.md

7 de 7 comprobaciones cumplidas
```

## python verificar_riesgos.py

```text
PASA  RIE-1 estructura -> 9 riesgos completos
PASA  RIE-2 residual coherente -> ninguna mitigacion sube ni deja
      igual el riesgo
PASA  RIE-3 evidencia -> 18 evidencias, todas como se declaro
PASA  RIE-4 limitaciones -> 4 limitaciones, cada una cubierta
PASA  RIE-5 supervision -> los riesgos altos que quedan tienen
      supervision
PASA  RIE-6 registro vigente -> registro de la matriz bac019f9ec36

6 de 6 comprobaciones cumplidas
```

## python verificar_readme.py

```text
PASA  README-1 secciones -> 10 secciones presentes
PASA  README-2 variables -> 4 variables, todas documentadas
PASA  README-3 comandos -> 14 comandos apuntan a archivos que existen
PASA  README-4 rutas -> 7 rutas citadas, todas existen
PASA  README-5 puertos -> puertos del README: 8000, 8080
PASA  README-6 secretos -> ninguna clave ni valor de secreto
PASA  README-7 version de Python -> el README y la imagen coinciden:
      Python 3.14
PASA  README-8 pruebas -> el comando de pruebas del README termina
      bien

8 de 8 comprobaciones cumplidas
```

## python generar_api_md.py --comprobar

```text
docs\api.md esta al dia con el servicio
```

## python -m pytest -q

```text
..................................................                       [100%]
============================== warnings summary ===============================
..\..\.venv\bloque37\Lib\site-packages\fastapi\telemetry\_api.py:10
  <repositorio>\.venv\bloque37\Lib\site-packages\fastapi\telemetry\_api.py:10: DeprecationWarning: The opentelemetry._logs module is deprecated since version 1.46.0 and will be removed in a future release. Use opentelemetry.logs instead.
    from opentelemetry._logs import Logger, LoggerProvider, SeverityNumber

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
50 passed, 1 warning in 0.50s
```
