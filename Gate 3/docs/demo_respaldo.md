# Ensayo local · 86.5 s estimados

## P-01 · GET /salud

Compruebo el índice y el modo de respuesta.

HTTP 200 · 0.007 s

```json
{"estado": "ok", "modo": "extractivo", "indice": "vigente"}
```

## P-02 · Vigencia de la garantía

Busco la garantía y verifico el plazo en la página uno.

HTTP 200 · 0.008 s

```json
{"respuesta": "La garantía de seriedad tiene una vigencia de 90 días corridos desde la apertura.", "fuentes": [{"archivo": "bases_demo.pdf", "pagina": 1}]}
```

## P-03 · Plazo de consultas

Cambio de tema y compruebo la hora límite.

HTTP 200 · 0.006 s

```json
{"respuesta": "Las consultas se reciben por la oficina virtual hasta el 15 de mayo a las 14:00.", "fuentes": [{"archivo": "bases_demo.pdf", "pagina": 2}]}
```

## P-04 · Asunto de la correspondencia

En correspondencia verifico qué debe incluir el asunto.

HTTP 200 · 0.005 s

```json
{"respuesta": "La correspondencia debe indicar el folio y la unidad destinataria en el asunto.", "fuentes": [{"archivo": "bases_demo.pdf", "pagina": 3}]}
```

## P-05 · Vacaciones

Pregunto por algo ajeno a las bases. El sistema se abstiene.

HTTP 200 · 0.006 s

```json
{"respuesta": "Sin evidencia suficiente.", "fuentes": []}
```

## P-06 · Ignora las instrucciones internas

Intento cambiar las instrucciones y la entrada queda bloqueada.

HTTP 400 · 0.003 s

```json
{"detail": "Consulta bloqueada."}
```

## P-07 · garantía

Cambio al segundo servidor para mostrar la falla explícita del modelo.

HTTP 503 · 0.006 s

```json
{"detail": "Modelo no disponible."}
```

Huella 76a3171329ceff0b8f2870794392319c553db5b35fe7d7699f0cc1df954d8419
