# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: http://127.0.0.1:8000

## GET /salud

Salud.

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 503 | Modelo no disponible |

**Campos de la respuesta**

| Campo | Significado |
|-------|-------------|
| `estado` | ok si hay un modelo que pueda responder; error si no. |
| `modelo_activo` | Modelo que atiende ahora: simulado, real o respaldo. Con estado error, ninguno. |
| `entorno` | Valor de ENTORNO: desarrollo o produccion. |
| `modelo` | configurado si hay GEMINI_API_KEY; sin clave si no. |
| `motivo` | Solo con estado error: por que no hay modelo. |

**Ejemplos**

#### E-01. El servicio esta listo

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "entorno": "desarrollo",
  "modelo": "sin clave",
  "estado": "ok",
  "modelo_activo": "simulado"
}
```

Se obtiene arrancando el servicio con `MODELO=real` y sin `GEMINI_API_KEY`.

#### E-08. El servicio pide un modelo que no esta disponible

```
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "entorno": "desarrollo",
  "modelo": "sin clave",
  "estado": "error",
  "modelo_activo": "ninguno",
  "motivo": "falta GEMINI_API_KEY"
}
```

## GET /envios/{pedido_id}

Consultar el estado de un envio.

**Parametro de ruta**

| Nombre | Regla | Descripcion |
|--------|-------|-------------|
| `pedido_id` | formato `^PED-\d{4}$` | Identificador con formato PED-0000. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 404 | El recurso no existe. |
| 422 | Entrada invalida. |

**Pedidos que existen (datos simulados)**

| Pedido | Estado |
|--------|--------|
| `PED-1001` | en transito, llega en 2 dias habiles |
| `PED-1002` | entregado |

Otro identificador válido da 404. Un formato inválido da 422.

**Ejemplos**

#### E-05. Un pedido que existe

```
curl -s http://127.0.0.1:8000/envios/PED-1001
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/envios/PED-1001'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "pedido_id": "PED-1001",
  "estado": "en transito, llega en 2 dias habiles"
}
```

#### E-06. Un pedido que no existe

```
curl -s http://127.0.0.1:8000/envios/PED-9999
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/envios/PED-9999'); print(r.status_code, r.json())"
```

Respuesta: estado **404**.

```json
{
  "codigo": "no_encontrado",
  "mensaje": "Pedido no encontrado"
}
```

#### E-07. Un identificador mal formado

```
curl -s http://127.0.0.1:8000/envios/1001
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/envios/1001'); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "pedido_id",
      "problema": "String should match pattern '^PED-\\d{4}$'"
    }
  ]
}
```

## POST /consultas

Consultar.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `pregunta` | 3 a 500 caracteres | Pregunta del usuario, entre 3 y 500 caracteres. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | Entrada invalida. |
| 503 | Modelo no disponible |

**Ejemplos**

#### E-02. Una pregunta que el manual responde

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cual es el plazo para devolver?"}'
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Cual es el plazo para devolver?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "Tienes 30 dias desde la compra para devolver.",
  "fuentes": [
    "manual.pdf"
  ]
}
```

#### E-03. Una pregunta que el manual no cubre

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Venden gift cards?"}'
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Venden gift cards?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "No encuentro esa informacion en el manual.",
  "fuentes": []
}
```

#### E-04. Falta el campo pregunta

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"question": "plazo para devolver"}'
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'question': 'plazo para devolver'}); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "pregunta",
      "problema": "Field required"
    }
  ]
}
```

Se obtiene arrancando el servicio con `MODELO=real` y sin `GEMINI_API_KEY`.

#### E-09. Una consulta cuando el modelo no esta disponible

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cual es el plazo para devolver?"}'
```

En Windows PowerShell con el entorno activo

```powershell
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Cual es el plazo para devolver?'}); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "codigo": "http_503",
  "mensaje": "falta GEMINI_API_KEY"
}
```

## Formato de los errores

Los errores de consultas y envíos usan estos campos. La ruta de salud devuelve su propio diagnóstico.

| Campo | Descripcion |
|-------|-------------|
| `codigo` | Codigo estable del error. |
| `mensaje` | Explicacion legible del error. |
| `campos` | Detalle por campo, si aplica. |
