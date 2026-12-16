# Verificación cruzada del despliegue

Revisor: Rodolfo Moscoso Araneda (autorrevisión)

Repositorio revisado: rodogma/IA_ACCENTURE_2026 (rama main, Bloque 38)

Fecha: 2026-12-16

**Nota para la evaluación.** Por el plazo de entrega y la falta de un compañero, el autor repitió las pruebas el mismo día en un clon nuevo de Codespaces. Recibió orientación para ejecutar los comandos. Quedan pendientes la revisión independiente o la autorrevisión diferida de al menos un día en una terminal nueva, siguiendo únicamente el README.

## Resultado por criterio

- VC-1 (clon limpio): PASA - Git descargó el repositorio en /tmp/revision_bloque38 y las pruebas se ejecutaron en Modulo_3/bloque_38 de ese clon.
- VC-2 (configuración documentada): PASA - ENT-3 confirmó que el README explica ENTORNO y GEMINI_API_KEY. En el clon, la API indicó desarrollo y sin clave.
- VC-3 (arranque con un comando): PASA - STK-2 confirmó que Docker Compose construyó y arrancó los servicios con la opción --wait.
- VC-4 (servicios sanos y alcanzables): PASA - STK-3 informó healthy para ambos servicios. La API respondió en el puerto 8000 y la interfaz en el 8080.
- VC-5 (comportamiento verificable): PASA - la interfaz devolvió HTTP 200 y un plazo de devolución de 30 días. La API superó 18 de 18 casos.
- VC-6 (sin secretos y apagado limpio): PASA - cada imagen superó los cinco controles de secretos. STK-7 confirmó que no quedaron contenedores del proyecto.

## Hallazgos

- Hallazgo 1 (VC-1): al repetir la ruta relativa desde dentro del bloque, Bash indicó que el directorio no existía.
  Decisión: aceptado - se comprobó la ruta del indicador de Bash y se continuó desde el clon correcto, sin volver a cambiar de carpeta.
