"""Muestra la respuesta del servicio a una peticion, sin red.

Uso:
    python mirar.py GET /envios/PED-1001
    python mirar.py POST /consultas '{"pregunta": "Hola?"}'
El cuerpo es JSON; admite escapes como \\u0301.
"""

import json
import sys

from fastapi.testclient import TestClient

from servicio.main import app


def main(argumentos):
    if len(argumentos) < 2:
        print(__doc__)
        return 2
    metodo, ruta = argumentos[0].upper(), argumentos[1]
    cuerpo = None
    if len(argumentos) > 2:
        cuerpo = json.loads(argumentos[2])
    with TestClient(app, raise_server_exceptions=False) as cliente:
        r = cliente.request(metodo, ruta, json=cuerpo)
    print(f"estado {r.status_code}")
    print(json.dumps(r.json(), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
