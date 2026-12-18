# Contrato de Folio

| Método | Ruta | Resultado |
|---|---|---|
| GET | /salud | 200 con estado del índice y modo configurado. 503 si falta el índice o el modo es inválido. No comprueba disponibilidad de Ollama. |
| POST | /consultas | JSON con pregunta de 3 a 400 caracteres. Devuelve respuesta y fuentes, o 400 por bloqueo, 422 por formato y 503 por indisponibilidad. |
| GET | /documento | PDF simulado para verificar la cita |
| GET | / | Interfaz de consulta |

```json
{"pregunta":"Vigencia de la garantía"}
```

```json
{"respuesta":"La garantía de seriedad tiene una vigencia de 90 días corridos desde la apertura.","fuentes":[{"archivo":"bases_demo.pdf","pagina":1}]}
```
