# Asistente de soporte · Bloque 38

La interfaz envía preguntas a la API de FastAPI por la red de Compose. La API responde con reglas locales y permite consultar pedidos. No hace llamadas a Gemini.

## Requisitos

Git, Docker con Compose v2 compatible con `--wait` y puertos libres 8000 y 8080. Para las pruebas se necesitan Python 3.11 o posterior con venv y acceso a internet. Estos comandos usan Bash en Codespaces o Linux.

Para empezar sin archivos previos, ejecuta desde una carpeta nueva o desde /tmp en Codespaces:

```bash
git clone https://github.com/rodogma/IA_ACCENTURE_2026.git soporte-revision
cd soporte-revision/Modulo_3/bloque_38
docker compose version
docker ps
```

En un clon existente, entra directamente en `Modulo_3/bloque_38`. Esta carpeta es la raíz del despliegue. Ejecuta allí todos los comandos restantes.

## Configuración

El arranque funciona sin credenciales. Para personalizarlo copia `.env.example` a `.env` con `cp -n .env.example .env`. Nunca subas el archivo local ni muestres su contenido en capturas.

- `ENTORNO` es texto elegido por quien despliega. Por defecto vale `desarrollo`.
- `GEMINI_API_KEY` es una clave opcional de Google AI Studio. Déjala vacía para esta práctica. La API solo indica si está configurada.
- `API_URL` es la dirección interna `http://api:8000`. Compose la define para la interfaz y espera a que la API esté sana.

## Cómo arrancar

```bash
docker compose up -d --build --wait
```

Abre la interfaz en http://127.0.0.1:8080 y la documentación de la API en http://127.0.0.1:8000/docs. En Codespaces abre la pestaña Puertos y selecciona el puerto 8080 con visibilidad privada. Las direcciones locales sirven desde la terminal remota.

## Cómo comprobar que funciona

```bash
docker compose ps
curl -fsS http://127.0.0.1:8000/salud
curl -fsSG http://127.0.0.1:8080/preguntar --data-urlencode "texto=Quiero devolver un producto"
```

Ambos servicios deben indicar `healthy`. La API devuelve `estado` igual a `ok`. Al preguntar por una devolución se esperan 30 días y la referencia manual.pdf, que es un dato simulado.

Para repetir las pruebas desde esta misma carpeta, ejecuta en orden:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python verificar_dockerfile.py
python verificar_dockerfile.py interfaz/Dockerfile
python buscar_secretos.py asistente-soporte/api:0.3
python buscar_secretos.py asistente-soporte/interfaz:0.1
python verificar_stack.py
docker compose ps -a
```

Cada Dockerfile debe pasar 7 reglas y cada imagen 5 controles de secretos. La búsqueda usa patrones conocidos y no garantiza detectar todas las credenciales. El verificador del despliegue levanta y detiene ambos servicios. Se esperan 7 comprobaciones, 18 casos correctos y ningún contenedor del proyecto.

## Cómo detener

```bash
docker compose down
docker compose ps -a
```

El segundo comando debe mostrar la lista vacía. Las imágenes quedan disponibles para repetir las pruebas.

## Problemas frecuentes

- Puerto ocupado. Comprueba `docker ps` y detén únicamente tu servicio anterior si usa 8000 u 8080.
- Error 502 o servicio sin salud. Consulta `docker compose logs --tail 30 api interfaz` y repite el arranque después de corregir el fallo.
- Mensaje «sin clave». Es normal con la configuración de prueba.
- Imagen ausente. Ejecuta `docker compose build` antes de repetir los controles de secretos.

## Verificación cruzada

El revisor debe usar un clon nuevo, seguir solo esta guía y registrar las seis evidencias en `docs/verificacion_cruzada.md`. El autor decide sobre cada hallazgo. Si no hay revisor disponible, espera al menos un día, ejecuta `docker compose down --rmi all` en el proyecto de prueba, abre una terminal nueva y repite desde un clon limpio. Identifica la autorrevisión y avisa al evaluador.

Con el registro completo, las imágenes construidas y el entorno activo, ejecuta `python verificar_entrega.py`. Debe indicar 7 de 7. ENT-6 permanece pendiente hasta documentar la revisión real.
