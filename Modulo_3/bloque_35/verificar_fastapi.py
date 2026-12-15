import sys
from importlib import import_module
from importlib.metadata import version
from pathlib import Path

if sys.version_info < (3, 10) or sys.prefix == sys.base_prefix:
    raise SystemExit("Usa un entorno virtual con Python 3.10 o superior.")

for linea in Path(__file__).with_name("requirements.txt").read_text().splitlines():
    paquete, esperada = linea.split("==")
    import_module(paquete)
    instalada = version(paquete)
    print(paquete, instalada)
    if instalada != esperada:
        raise SystemExit(f"Se requiere {paquete}=={esperada}")
print("Importaciones correctas")
