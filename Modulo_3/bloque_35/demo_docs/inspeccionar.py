import importlib
import json
import sys

from fastapi.testclient import TestClient

nombre = sys.argv[1] if len(sys.argv) > 1 else "main_v1"
modulo = importlib.import_module(nombre)
cliente = TestClient(modulo.app)
esquema = cliente.get("/openapi.json").json()
operacion = esquema["paths"]["/consultas"]["post"]
contenido = operacion["requestBody"]["content"]["application/json"]

print("resumen:", operacion.get("summary"))
print("descripcion:", repr(operacion.get("description")))
print("cuerpo de la peticion:", json.dumps(contenido["schema"]))
respuesta_200 = operacion["responses"]["200"]["content"]
print(
	"respuesta 200:",
	json.dumps(respuesta_200["application/json"]["schema"]),
)
print(
	"esquemas definidos:",
	sorted(esquema.get("components", {}).get("schemas", {})),
)