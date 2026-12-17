# Ficha de diseño funcional · Asistente de soporte

Alcance de prueba basado en la ficha práctica del Bloque 34 y en los contratos de Consulta y EstadoEnvio del servicio de este bloque. El manual y los pedidos son simulados.

Imprescindible: RF-01, RF-02, RF-03

| Requisito | Función | Contrato |
|---|---|---|
| RF-01 | Consultar por texto | POST /consultas recibe pregunta de 3 a 500 caracteres tras recortar espacios. Si falta o incumple la longitud, devuelve 422 y entrada_invalida. |
| RF-02 | Citar el manual | Una respuesta respaldada incluye la fuente. Para temas no cubiertos, la lista queda vacía. |
| RF-03 | Consultar el envío | GET /envios/{pedido_id} acepta PED- seguido de cuatro dígitos. Un formato incorrecto devuelve 422. |

| Criterio | Requisito | Evidencia esperada |
|---|---|---|
| CA-01 | RF-01 | Una consulta válida devuelve 200 con respuesta y fuentes en JSON. |
| CA-02 | RF-02 | El plazo de devolución es de 30 días y se cita manual.pdf. |
| CA-03 | RF-02 | Una consulta fuera del manual indica que falta información y devuelve fuentes vacías. |
| CA-04 | RF-03 | Para un pedido existente se entrega su identificador y estado. Para uno válido sin registro se devuelve 404 y no_encontrado. |

CA-04 se explicita aquí a partir del contrato de la ruta y de la consigna. La ficha práctica previa omitía ese criterio.
