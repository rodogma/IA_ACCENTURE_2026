# Bloque 41 · Registro de una ejecución completa

Este bloque reutiliza la aplicación y los 16 escenarios end-to-end del Bloque 40 para registrar una ejecución reproducible. La interfaz escucha en el puerto 8080 y llama a la API en el 8000. El manual de soporte y las respuestas del modelo son simulados; no se usan datos ni credenciales reales.

## Evidencia requerida

`docs/bitacora_ajustes.md` conserva las decisiones de ajuste. `registrar_ejecucion.py` genera en `docs/registro_ejecucion.md` una captura con el hash del código, los escenarios, las pruebas, la salud de Compose y una búsqueda de patrones de secretos. Después completa las tres secciones de reflexión con lo que viste en tu propia corrida y ejecuta el verificador.

## Ejecución en Codespaces

Abre el repositorio actualizado en Codespaces y ejecuta los comandos en una terminal Bash, desde la raíz del repositorio. Si los puertos están ocupados por otra actividad, detén primero su composición desde la carpeta de esa actividad.

```bash
cd /workspaces/IA_ACCENTURE_2026/Modulo_3/bloque_41
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q tests/parciales
docker compose up -d --build --wait
docker compose ps
python ejecutar_escenarios.py --dos-veces
python registrar_ejecucion.py --escribir
```

Abre `docs/registro_ejecucion.md` y reemplaza el texto entre corchetes de **Qué se observó**, **Qué no se probó** y **Siguiente paso** usando lo que efectivamente ocurrió. Luego ejecuta:

```bash
python verificar_registro.py
docker compose down
```

El registro se considera listo cuando el verificador indica 6 de 6. Si Compose no arranca o los escenarios fallan, conserva ese resultado y corrige la causa antes de registrar una corrida final; no edites los valores automáticos a mano.

## Publicar la actividad

Primero publica el código del bloque. Después genera el registro para que contenga el hash de ese código, completa la reflexión y valida los seis criterios. Finalmente publica el registro:

```bash
git add Modulo_3/bloque_41
git commit -m "Agrega Bloque 41 y registro de ejecución"
git push origin main
```

Tras generar y validar el registro, añade el documento, crea un segundo commit y vuelve a hacer `git push origin main`.
