# Pruebas del Bloque 38 en GitHub Codespaces

El 16 de diciembre de 2026 se probaron los dos servicios desde la rama `main`, en `Modulo_3/bloque_38`, con Docker Compose v5.6.1. Este registro resume la salida de la terminal del autor.

| Comando | Resultado |
| --- | --- |
| `python verificar_dockerfile.py` | 7/7 reglas |
| `python verificar_dockerfile.py interfaz/Dockerfile` | 7/7 reglas |
| `python buscar_secretos.py asistente-soporte/api:0.3` | 5/5 controles |
| `python buscar_secretos.py asistente-soporte/interfaz:0.1` | 5/5 controles |
| `python verificar_stack.py` | 7/7 comprobaciones |

Compose validó la configuración y arrancó la API y la interfaz con estado `healthy`. La consulta a `http://localhost:8000/salud` devolvió `{"estado":"ok","entorno":"desarrollo","modelo":"sin clave"}`.

La interfaz en el puerto 8080 consultó a la API. La pregunta «Quiero devolver un producto» recibió una respuesta con plazo de 30 días y la referencia `manual.pdf`. Pasaron los 18 casos de la API. Tras el apagado, STK-7 confirmó que no quedaban contenedores del proyecto.

La revisión desde un clon limpio se registra por separado en [Verificación cruzada](verificacion_cruzada.md).
