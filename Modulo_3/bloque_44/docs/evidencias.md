# Evidencias del Bloque 44

Repositorio [IA_ACCENTURE_2026](https://github.com/rodogma/IA_ACCENTURE_2026) · Modulo_3/bloque_44

| Prueba sobre copia | Resultado observado |
|---|---|
| README inicial | 2 de 8 reglas. Los títulos eran texto sin formato. |
| Antes del commit | FRIO-1 falló porque faltaba el README en Git. |
| Script inexistente.py | README-3 indicó que faltaba el archivo. |
| Puerto 9090 en lugar de 8080 | README-5 identificó ambos puertos. |
| Python 3.10 en lugar de 3.14 | README-7 identificó la diferencia con Dockerfile. |

## python verificar_readme.py

```text
PASA  README-1 secciones -> 10 secciones presentes
PASA  README-2 variables -> 4 variables, todas documentadas
PASA  README-3 comandos -> 10 comandos apuntan a archivos que existen
PASA  README-4 rutas -> 7 rutas citadas, todas existen
PASA  README-5 puertos -> puertos del README: 8000, 8080
PASA  README-6 secretos -> ninguna clave ni valor de secreto
PASA  README-7 version de Python -> el README y la imagen coinciden:
      Python 3.14
PASA  README-8 pruebas -> el comando de pruebas del README termina
      bien

8 de 8 comprobaciones cumplidas
```

## python contar_friccion.py --readme README.md

```text
Descripción            2
Instalación            2
Configuración          1
Cómo arrancar          1
Cómo comprobar         1
Decisiones             1
Estructura             1
Limitaciones           1
Problemas frecuentes   1
Requisitos             1
12 fricciones en 10 secciones
README.md tiene las 10 secciones del diario
```

## python probar_en_frio.py

```text
PASA  FRIO-1 clon limpio -> 34 archivos llegan desde git
PASA  FRIO-2 instalacion -> 2 comandos del README terminaron bien
PASA  FRIO-3 pruebas -> 41 passed in 0.24s
PASA  FRIO-4 arranque -> /salud responde {'estado': 'ok', 'entorno':
      'desarrollo', 'modelo': 'sin clave'}
PASA  FRIO-5 consulta -> fuentes: ['manual.pdf']

5 de 5 pasos cumplidos
```
