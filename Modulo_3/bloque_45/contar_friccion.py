"""Cuenta las filas del diario y busca sus secciones en el README."""
import argparse
import re
import unicodedata
from collections import Counter
from pathlib import Path


def normal(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower())
                   if not unicodedata.combining(c))


def secciones(texto):
    partes = re.split(r"^## +(.+)$", texto, flags=re.M)
    return {normal(k.strip()): v.strip() for k, v in zip(partes[1::2], partes[2::2])}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    ruta = parser.parse_args().readme
    diario = Path("docs/diario_de_friccion.md").read_text(encoding="utf8")
    cuentas = Counter(re.findall(r"^\| F-\d+ \| ([^|]+?) \|", diario, re.M))
    bloques = secciones(ruta.read_text(encoding="utf8"))
    faltan = []
    for nombre, cantidad in cuentas.items():
        print(f"{nombre:22} {cantidad}")
        if not any(normal(nombre) in k and v for k, v in bloques.items()):
            faltan.append(nombre)
    print(f"{sum(cuentas.values())} fricciones en {len(cuentas)} secciones")
    for nombre in faltan:
        print("FALTA la seccion", nombre)
    if faltan or not cuentas:
        return 1
    print(f"{ruta} tiene las {len(cuentas)} secciones del diario")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
