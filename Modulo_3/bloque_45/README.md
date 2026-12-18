# Asistente de soporte · Bloque 45

## Descripción

La API responde preguntas de devoluciones y envíos con citas del manual simulado. Consulta pedidos mediante `GET /envios/{pedido_id}`. Prueba PED-1001 (en tránsito) o PED-1002 (entregado). Un identificador válido desconocido devuelve 404.

## Requisitos

Usa Git, Python 3.14 como en el Dockerfile y acceso a los paquetes de pip durante la instalación. Deja libre el puerto 8000. La interfaz web requiere además Docker con Compose y el puerto 8080.

## Instalación para desarrollo

En el repositorio IA_ACCENTURE_2026 entra en Modulo_3/bloque_45. Ejecuta todos los comandos desde esa carpeta. En Linux, macOS o Codespaces usa Bash.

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
python verificar_decisiones.py
python verificar_riesgos.py
python generar_api_md.py --comprobar
python verificar_readme.py
python contar_friccion.py --readme README.md
python probar_en_frio.py
```

Espera 7 comprobaciones de decisiones, 6 de riesgos, 9 ejemplos de API vigentes, 8 reglas cumplidas, 10 secciones del diario y 5 pasos en frío. El verificador lee tu carpeta actual. La prueba en frío instala dependencias y ejecuta las instrucciones del último commit en un clon temporal. Úsala solo con código de confianza.

## Decisiones técnicas

El [registro de arquitectura](docs/decisiones.md) detalla el contexto, las alternativas y los costos de cada decisión.

| ID | Decisión | Consecuencia |
|---|---|---|
| D-01 | Buscar palabras clave en el manual | La consulta es reproducible, pero depende del vocabulario. |
| D-02 | Usar el simulador por defecto | El modo real sin respaldo devuelve 503 mientras falte la integración. |
| D-03 | Validar entradas y contratos con Pydantic | Una pregunta inválida devuelve 422 sin repetir el texto recibido. |
| D-04 | Filtrar preguntas, fragmentos y respuestas | Se bloquean cifras sin respaldo. Algunas afirmaciones todavía requieren revisión. |
| D-05 | Separar API e interfaz en Compose | La interfaz usa la dirección de la API y queda aislada de la clave. |
| D-06 | Generar la [referencia de la API](docs/api.md) con ejemplos ejecutables | Cada operación nueva exige un ejemplo. Ejecuta `python generar_api_md.py` para actualizar el documento. |

## Limitaciones

El [inventario de limitaciones](docs/limitaciones.md) conecta cada caso con su evidencia y la [matriz de riesgos](docs/matriz_riesgos.md).

| ID | Comportamiento observado |
|---|---|
| LIM-01 | «¿Cómo envío una reclamación?» recibe el plazo de transporte. |
| LIM-02 | «return policy» y «¿Cuánto tarda mi pedido?» no activan la búsqueda esperada. |
| LIM-03 | Una orden con guiones puede eludir el filtro. |
| LIM-04 | Una respuesta correcta puede añadir una promesa de reembolso sin respaldo. |
| LIM-05 | El detector no contrasta cifras escritas en letras. |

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
| Falta el módulo servicio | Comprueba que estás en bloque_45 con el entorno activo y usa el comando de pytest indicado arriba. |
| PowerShell impide la activación | Abre CMD y ejecuta `.venv\Scripts\activate.bat`. |
| La prueba en frío lee instrucciones anteriores | Comprueba `git status --short` y guarda en un commit los cambios revisados antes de repetirla. |
