"""Ejecuta una mutación en una copia temporal del código y sus pruebas."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def ejecutar(copia, prueba):
    entorno = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
    for variable in ("PYTHONPATH", "PYTEST_ADDOPTS", "ENTORNO", "GEMINI_API_KEY"):
        entorno.pop(variable, None)
    return subprocess.run(
        [sys.executable, "-B", "-m", "pytest", str(prueba), "-q", "--tb=no"],
        cwd=copia, env=entorno, capture_output=True, text=True,
    )


def main(archivo, viejo, nuevo, prueba):
    origen, test = Path(archivo), Path(prueba)
    if (origen.parent != Path("servicio") or test.parent != Path("tests/parciales")
            or not origen.is_file() or not test.is_file()
            or origen.suffix != ".py" or not test.match("test_*.py")):
        print("ERROR revisa las rutas desde la carpeta bloque_39")
        return 2
    texto = origen.read_text(encoding="utf-8")
    if not viejo or texto.count(viejo) != 1 or viejo == nuevo:
        print("ERROR usa un texto único y un reemplazo diferente")
        return 2
    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp)
        for carpeta in (origen.parent, test.parent):
            (copia / carpeta).mkdir(parents=True)
            for ruta in carpeta.glob("*.py"):
                shutil.copyfile(ruta, copia / ruta)
        inicial = ejecutar(copia, test)
        if inicial.returncode:
            print("ERROR la prueba original no pasa", inicial.stdout, inicial.stderr)
            return 2
        (copia / origen).write_text(texto.replace(viejo, nuevo), encoding="utf-8")
        resultado = ejecutar(copia, test)
    fallos = re.findall(r"^FAILED (\S+)", resultado.stdout, re.MULTILINE)
    if resultado.returncode == 1 and fallos:
        print(f"DETECTADO: {len(fallos)} prueba(s) de {prueba}")
        for nombre in fallos:
            print("  ", nombre.split("::")[-1])
        return 0
    if resultado.returncode:
        print("ERROR no se pudieron ejecutar las pruebas", resultado.stdout, resultado.stderr)
        return 2
    print(f"NO DETECTADO en {prueba}")
    return 1


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit("Uso: python verificar_defectos.py ARCHIVO ORIGINAL REEMPLAZO PRUEBA")
    sys.exit(main(*sys.argv[1:]))
