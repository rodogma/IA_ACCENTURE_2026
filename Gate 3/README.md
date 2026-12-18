# Folio · Gate 3

## Problema y requisitos

Quien prepara correspondencia necesita encontrar una condición en bases extensas y verificarla antes de responder. Folio recupera un pasaje y abre la página original. La meta es responder en menos de dos segundos en la demo local y abstenerse ante una pregunta sin coincidencias. Solo usa tres páginas ficticias. No reproduce la plataforma privada ni consulta su correspondencia.

## Instalación

Desde la raíz del repositorio, con Python 3.14, Git y acceso a pip, entra al proyecto.

```bash
cd "Gate 3"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m servicio.preparar
```

En PowerShell reemplaza la línea de activación por `.\.venv\Scripts\Activate.ps1`. Ejecuta el resto desde esta carpeta. El preparador genera datos locales ignorados por Git. Conserva el PDF si ya existe y actualiza el índice si cambia su firma.

## Ejecución local

```bash
python -m uvicorn servicio.main:app --host 127.0.0.1 --port 8000
```

Abre http://127.0.0.1:8000, escribe «Vigencia de la garantía», pulsa «Buscar documentos» y abre la página 1. Debes ver 90 días. Para demostrar la correspondencia, busca 1042. Puedes filtrar por tipo y año, ver el PDF, abrir el correo simulado y generar un resumen extractivo. Las tarjetas son sugerencias y algunas quedan fuera del corpus. La aplicación usa datos locales sin acceso a Drive. La especificación interactiva está en /docs. Para el último paso abre otra terminal en esta carpeta con el entorno activo y ejecuta `FOLIO_MODELO=desactivado python -m uvicorn servicio.main:app --port 8001` en Bash. En PowerShell establece primero `$env:FOLIO_MODELO="desactivado"` y ejecuta `python -m uvicorn servicio.main:app --port 8001`. Usa http://127.0.0.1:8001 para consultar «garantía». Cierra ambas terminales con Ctrl+C antes del ensayo automatizado.

## Arquitectura y configuración

PyMuPDF extrae páginas fuera de la consulta. SQLite FTS5 clasifica los fragmentos con BM25. FastAPI valida la pregunta, filtra candidatos y devuelve una cita. El navegador muestra texto plano y enlaza el PDF. El OCR del módulo original queda deshabilitado para el corpus digital.

`FOLIO_MODELO` usa `extractivo` por defecto. El modo opcional `ollama` requiere un servidor local en 127.0.0.1:11434 con qwen2.5:0.5b disponible. Selecciona un número de pasaje y solo se muestra la cita literal. Se prueba con un doble. No necesita clave. El contenedor de la demo usa modo extractivo.

## Pruebas y defensa

```bash
python -m pytest -q
python ensayo_demo.py --escribir
python ensayo_demo.py --comprobar
python medir_guion.py
python verificar_gate3.py --escribir
```

El ensayo local reserva dos puertos libres automáticamente. Compose y el modo `--externo` usan los puertos 8000 y 8001. El informe sin Docker es provisional y devuelve código 2. El respaldo se actualiza solo al superar todos los pasos.

## Docker y Codespaces

Desde esta carpeta ejecuta `docker compose up -d --build --wait` y `python ensayo_demo.py --externo`. En Codespaces abre los puertos 8000 y 8001 con visibilidad privada. Detén con `docker compose down`. Para evaluar desde cero, con Docker activo y puertos libres, ejecuta lo siguiente en Bash.

```bash
set -o pipefail
python verificar_gate3.py --con-docker --escribir | tee docs/salida_docker.txt
```

El verificador administra el proyecto Compose folio-gate3. Revisa el [informe](docs/gate3.md) y conserva la salida para la entrega. Si falta el índice, vuelve a ejecutar `python -m servicio.preparar`. Si el puerto está ocupado, detén la instancia anterior.

## Evidencia y límites

Consulta la [API](docs/api.md), [decisiones](docs/decisiones.md), [pruebas](docs/matriz_pruebas.md), [riesgos](docs/matriz_riesgos.md), [defensa](docs/defensa.md), [presentación](docs/presentacion.pptx) y [respaldo](docs/demo_respaldo.md). La búsqueda léxica puede confundir temas y omitir sinónimos. Sin control de acceso por usuario, limita esta aplicación al entorno de demostración y nunca uses documentos reales.

Para la transferencia, otra persona debe instalar el proyecto siguiendo esta guía, abrir la cita y repetir el caso sin evidencia. Registra tiempo, dudas y resultado en [transferencia](docs/transferencia.md).
