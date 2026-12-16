# Plan de pruebas parciales

| Componente | Entrada | Salida | Doble | Archivo | Defecto introducido | Detectado |
|---|---|---|---|---|---|---|
| recuperar | pregunta (texto) | lista de {fuente, texto} | ninguno | tests/parciales/test_recuperar.py | clave "texto" renombrada a "contenido" | sí |
| construir_prompt | pregunta y fragmentos | texto del prompt | fragmentos escritos a mano | tests/parciales/test_prompt.py | el prompt pierde el contexto | sí |
| ModeloSimulado.generar | texto del prompt | texto de la respuesta | modelo simulado | tests/parciales/test_modelo.py | devuelve un diccionario en lugar de un texto | sí |
| empaquetar | texto y fragmentos | Respuesta con texto y lista de fuentes únicas | fragmentos escritos a mano | tests/parciales/test_empaquetar.py | repite las fuentes | sí |
| configuración | variables de entorno | entorno, clave, estado del modelo | monkeypatch con valores falsos | tests/parciales/test_config.py | pedir la clave sin ella ya no falla | sí |
| consulta_pedido | identificador de pedido | texto o None | datos simulados | tests/parciales/test_envios.py | devuelve "desconocido" en lugar de None | sí |

## Ejecución local

Desde la raíz del repositorio entra en Modulo_3/bloque_39. Activa un entorno virtual con Python 3.14 e instala las dependencias una vez. Las pruebas funcionan sin red, claves ni contenedores.

```sh
python -m pip install -r requirements-dev.txt
python -m pytest tests/parciales -q
python diagnostico.py
python verificar_parciales.py
```

## Defectos reproducibles

Ejecuta estos comandos en Bash desde la carpeta del bloque. Cada comando comprueba la versión original, modifica una sola coincidencia en una copia temporal y descarta la copia al terminar. El código de salida 0 indica detección, 1 indica un defecto inadvertido y 2 indica un error de preparación o ejecución.

```bash
python verificar_defectos.py servicio/cadena.py '"texto": e[' '"contenido": e[' tests/parciales/test_recuperar.py
python verificar_defectos.py servicio/cadena.py '{contexto}' '' tests/parciales/test_prompt.py
python verificar_defectos.py servicio/cadena.py 'return lineas[0] if lineas else SIN_INFORMACION' 'return {"respuesta": lineas[0]} if lineas else SIN_INFORMACION' tests/parciales/test_modelo.py
python verificar_defectos.py servicio/cadena.py 'if fragmento["fuente"] not in fuentes:' 'if True:' tests/parciales/test_empaquetar.py
python verificar_defectos.py servicio/config.py 'if not clave:' 'if False:' tests/parciales/test_config.py
python verificar_defectos.py servicio/logica.py 'return PEDIDOS.get(pedido_id)' 'return PEDIDOS.get(pedido_id, "desconocido")' tests/parciales/test_envios.py
```

## Evidencia local

Pasaron 36 pruebas en el código original. El plan cubre 28 de componentes. Las otras ocho corresponden a tres pruebas de cadena y cinco de contratos. Las huellas SHA-256 de los módulos de servicio coincidieron antes y después de las seis mutaciones.

Pruebas que fallaron en cada copia modificada:

- test_recuperar.py: test_devolucion_trae_el_fragmento_de_devoluciones, test_envio_trae_el_fragmento_de_envios, test_contrato_cada_fragmento_tiene_fuente_y_texto.
- test_prompt.py: test_incluye_pregunta_y_contexto, test_varios_fragmentos_en_orden.
- test_modelo.py: test_responde_con_la_primera_linea, test_contrato_devuelve_texto.
- test_empaquetar.py: test_no_repite_fuentes_y_conserva_orden.
- test_config.py: test_sin_clave_pedirla_falla_nombrando_la_variable, test_contrato_la_clave_es_un_texto_y_no_se_filtra_al_error.
- test_envios.py: test_pedido_inexistente_devuelve_none, test_no_corrige_identificadores_mal_escritos.
