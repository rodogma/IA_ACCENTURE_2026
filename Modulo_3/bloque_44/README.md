# Asistente de soporte · Bloque 44

## Descripción

La API responde preguntas de devoluciones y envíos con citas del manual simulado. Consulta pedidos mediante `GET /envios/{pedido_id}`. Prueba PED-1001 (en tránsito) o PED-1002 (entregado). Un identificador válido desconocido devuelve 404.

## Requisitos

Usa Git, Python 3.14 como en el Dockerfile y acceso a los paquetes de pip durante la instalación. Deja libre el puerto 8000. La interfaz web requiere además Docker con Compose y el puerto 8080.

## Instalación para desarrollo

En el repositorio IA_ACCENTURE_2026 entra en Modulo_3/bloque_44. Ejecuta todos los comandos desde esa carpeta. En Linux, macOS o Codespaces usa Bash.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

En Windows usa PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Configuración

El entorno simulado funciona con los valores predeterminados. Compose lee `.env` si copias `.env.example` mediante `cp .env.example .env`. Uvicorn local toma las variables del proceso. Mantén las claves fuera de Git.

| Variable | Tipo | Valor inicial y uso |
|---|---|---|
| `ENTORNO` | (configuración) | desarrollo, visible en salud |
| `MODELO` | (configuración) | simulado, usa fragmentos del manual |
| `PERMITIR_RESPALDO` | (configuración) | 0, con 1 permite el simulador si se solicita el modelo real y no está disponible |
| `GEMINI_API_KEY` | (secreto) | Vacía. El cliente real todavía no está integrado. |

Compose fija la dirección interna de la interfaz en http://api:8000.

## Cómo arrancar

Para iniciar solo la API con el entorno activo, deja esta terminal abierta.

```bash
python -m uvicorn servicio.main:app --host 127.0.0.1 --port 8000
```

Para utilizar también la interfaz, detén primero Uvicorn con Ctrl+C y ejecuta `docker compose up -d --build --wait`. Comprueba con `docker compose ps` que api e interfaz estén saludables.

## Cómo comprobar que funciona

Abre http://127.0.0.1:8000/salud. El estado debe ser `ok`. El mensaje «sin clave» indica que no hay credencial configurada y permite usar el simulador.

En http://127.0.0.1:8000/docs abre `POST /consultas`, pulsa **Try it out**, pega el cuerpo y pulsa **Execute**.

```json
{"pregunta":"¿Cuál es el plazo para devolver un producto?"}
```

Espera HTTP 200, un plazo de 30 días desde la compra y la fuente manual.pdf. Con Compose puedes escribir la misma pregunta en http://127.0.0.1:8080.

## Pruebas

Con el entorno activo, ejecuta las pruebas y revisa la documentación. Detén cualquier servicio del puerto 8000 antes de la última orden.

```bash
python -m pytest -q
python verificar_readme.py
python contar_friccion.py --readme README.md
python probar_en_frio.py
```

Espera 8 reglas cumplidas, 10 secciones del diario y 5 pasos en frío. El verificador lee tu carpeta actual. La prueba en frío instala dependencias y ejecuta las instrucciones del último commit en un clon temporal. Úsala solo con código de confianza.

## Decisiones técnicas

| Decisión | Motivo y efecto |
|---|---|
| Recuperación por palabras y modelo simulado | Un manual pequeño permite repetir los resultados sin enviar consultas a terceros. |
| Validación con Pydantic | Los contratos detectan entradas inválidas y permiten responder con un error 422 sin repetir la consulta. |
| Filtros en entrada, fragmentos y salida | Se descartan instrucciones sospechosas y respuestas con cifras o fuentes sin respaldo. |
| Interfaz y API separadas | La interfaz necesita únicamente la dirección de la API y puede desplegarse sin credenciales del modelo. |

## Limitaciones

«¿Cómo envío una reclamación?» puede activar la respuesta sobre transporte. Las reglas también pueden omitir cifras en letras o promesas añadidas. Contrasta las respuestas dudosas con el manual. Mantén el modo simulado para esta práctica.

## Estructura del repositorio

| Ruta del bloque | Contenido |
|---|---|
| `servicio/main.py` | Rutas de la API |
| `servicio/cadena.py` | Recuperación y filtros |
| `interfaz/` | Aplicación web |
| `compose.yaml` | Servicios y puertos |
| `requirements-dev.txt` | Dependencias de desarrollo |
| `tests/parciales/` | Pruebas del servicio y del README |
| `docs/diario_de_friccion.md` | Preguntas que debe resolver esta guía |

## Problemas frecuentes

| Síntoma | Acción |
|---|---|
| Puerto 8000 ocupado | Detén Uvicorn con Ctrl+C o ejecuta `docker compose down` en la carpeta del proyecto que ocupa el puerto. |
| Falta el módulo servicio | Comprueba que estás en bloque_44 con el entorno activo y usa el comando de pytest indicado arriba. |
| PowerShell impide la activación | Abre CMD y ejecuta `.venv\Scripts\activate.bat`. |
| La prueba en frío lee instrucciones anteriores | Comprueba `git status --short` y guarda en un commit los cambios revisados antes de repetirla. |
