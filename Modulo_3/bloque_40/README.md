# Bloque 40 · Ejecución de extremo a extremo

La interfaz recibe la pregunta en el puerto 8080 y consulta la API en el 8000. La cadena usa el manual simulado y un modelo local. No requiere credenciales.

## Repetir en Codespaces

Desde la raíz del repositorio actualizado, usa una terminal Bash con Docker Compose v2 o posterior y los puertos 8000 y 8080 libres. Si sigue activo el Bloque 38, detén su composición primero.

```bash
cd Modulo_3/bloque_40
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
docker compose up -d --build --wait
docker compose ps
python ejecutar_escenarios.py --dos-veces
python verificar_ejecucion.py
```

Espera 38 pruebas, dos servicios saludables, 16 escenarios y cinco comprobaciones. La [bitácora](docs/bitacora_ajustes.md) detalla las dos mejoras. Para comparar la API directamente usa `python ejecutar_escenarios.py --destino api --dos-veces`.

## Comprobar los fallos sin alterar el repositorio

Ejecuta desde la carpeta del bloque con los servicios activos. La primera comprobación debe detenerse en EJE-3. El segundo comando de prueba cambia solo una copia temporal de la bitácora y debe fallar en EJE-5.

```bash
docker compose stop interfaz
python verificar_ejecucion.py
docker compose up -d --wait
python - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import verificar_ejecucion as v
with TemporaryDirectory() as d:
    original = v.BITACORA.read_text(encoding="utf-8")
    v.BITACORA = Path(d) / "bitacora.md"
    v.BITACORA.write_text(original.replace("| 16 de 16 | conservar", "| 15 de 16 | conservar"), encoding="utf-8")
    assert not v.ejecutar()
PY
```

Para provocar la regresión E-07 en una copia temporal, reconstruye la API con la instrucción anterior. EJE-4 debe indicar 15 de 16 y EJE-5 debe advertir la diferencia. La última reconstrucción vuelve a usar los archivos originales.

```bash
(
  set -e
  temporal=$(mktemp -d)
  cp -r servicio Dockerfile requirements.txt "$temporal/"
  sed -i 's/Responde usando todo el contexto y solo sus datos/Responde solo con el contexto/' "$temporal/servicio/cadena.py"
  docker build -t soporte-e2e/api:0.4 "$temporal"
  docker compose up -d --no-build --force-recreate --wait
  python verificar_ejecucion.py || echo "Comprueba EJE-4 y EJE-5 en la salida"
)
docker compose up -d --build --force-recreate --wait
python verificar_ejecucion.py
docker compose down
```

## Evidencia local del 17 de diciembre de 2026

La siguiente salida proviene de dos procesos Uvicorn por HTTP en Windows. Se comprobó el corte en EJE-3, la discrepancia en EJE-5 con una bitácora temporal y el fallo EJE-4 al restaurar la instrucción anterior en memoria. Al reiniciar con el código corregido, el verificador terminó con código 0.

```text
PASA  EJE-1 escenarios completos -> 16 escenarios en 7 categorias
PASA  EJE-2 bitácora de ajustes -> 2 iteraciones, 2 con mejora conservada
PASA  EJE-3 la solución responde -> la interfaz y la API responden en /salud
PASA  EJE-4 los escenarios se cumplen -> 16 de 16 escenarios cumplidos
PASA  EJE-5 repetible y coherente con la bitácora -> dos corridas iguales; 16 de 16 como en la bitácora
```

Falta repetir en Docker Compose y comparar con una ejecución independiente en otro clon.
