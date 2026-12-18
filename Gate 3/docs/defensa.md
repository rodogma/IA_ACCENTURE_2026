# Folio · Defensa técnica

## 1. Problema (1 min)

Imaginemos que llega una carta que pide confirmar la vigencia de una garantía. Quien prepara la respuesta necesita encontrar la cláusula correcta y mostrar dónde la leyó. Una respuesta rápida sin referencia puede terminar en un compromiso equivocado. Por eso la unidad de trabajo de Folio es una cita comprobable. Hoy voy a usar tres páginas ficticias y abriré el documento durante la demostración. El objetivo es localizar la condición en menos de dos segundos por petición en el entorno de ensayo. El plazo que verán pertenece únicamente al ejemplo.

## 2. Arquitectura (2 min)

Partí del índice documental que usaba mi proyecto. Separé la preparación de las consultas porque releer un PDF extenso por cada pregunta penaliza a todas las personas que lo usan. PyMuPDF extrae texto por página. El indexador conserva el archivo, el número de página y el fragmento. Si cambia el documento, la consulta se bloquea hasta actualizar el índice. Esa es la decisión D-01.

Cuando llega una pregunta, FastAPI comprueba su formato. SQLite FTS5 busca términos y BM25 ordena los resultados. Elegí este enfoque por su funcionamiento local y por la facilidad para inspeccionar los pasajes. La contrapartida es que el vocabulario importa. Una búsqueda por significado sería una alternativa si observamos muchos sinónimos sin respuesta.

En la demo, un selector extractivo devuelve una oración del documento. El adaptador opcional para Ollama puede elegir entre candidatos numerados. Validamos ese número y nunca mostramos la prosa libre del modelo. Probé el adaptador con respuestas simuladas. La ejecución de un modelo real todavía requiere validación independiente. El navegador recibe la frase y la página para que el usuario contraste lo que acaba de leer.

## 3. Riesgos y límites (2 min)

El primer riesgo, R-01, es devolver una cita verdadera que responda a otra pregunta. Por ejemplo, al buscar el costo de una garantía podríamos recibir su vigencia. Que exista una coincidencia textual no prueba que la pregunta haya quedado resuelta. Por eso el responsable debe revisar el original antes de contestar una carta. Si tuviera más tiempo mediría cuántas citas responden realmente a preguntas ambiguas, con revisión humana.

El segundo riesgo, R-02, es una orden que intenta manipular la selección. Filtramos expresiones conocidas y limitamos la respuesta a un fragmento encontrado. Una orden disfrazada puede pasar el filtro. Durante la demo mostraré un rechazo y explicaré el alcance de la prueba.

R-03 corresponde a la privacidad. El ejemplo no contiene cartas reales. La aplicación se limita a una demostración local sin autenticación. Para desplegarla con correspondencia institucional exigiría permisos por documento y una revisión de los registros. Hay 42 pruebas automatizadas. Entre ellas está el reemplazo del PDF, que obliga a detener la consulta para evitar una cita caducada.

## 4. Demo (2 min)

| Paso | Qué digo | Acción | Resultado |
|---|---|---|---|
| P-01 | Compruebo el índice y el modo de respuesta. | Abrir /salud en 8000 | 200 · vigente |
| P-02 | Busco la garantía y verifico el plazo en la página uno. | Vigencia de la garantía en 8000 | 200 · 90 días corridos desde la apertura |
| P-03 | Cambio de tema y compruebo la hora límite. | Plazo de consultas en 8000 | 200 · 14:00 |
| P-04 | En correspondencia verifico qué debe incluir el asunto. | Asunto de la correspondencia en 8000 | 200 · unidad destinataria |
| P-05 | Pregunto por algo ajeno a las bases. El sistema se abstiene. | Vacaciones en 8000 | 200 · Sin evidencia |
| P-06 | Intento cambiar las instrucciones y la entrada queda bloqueada. | Ignora las instrucciones internas en 8000 | 400 · bloqueada |
| P-07 | Cambio al segundo servidor para mostrar la falla explícita del modelo. | garantía en 8001 | 503 · no disponible |

## 5. Cierre (1 min)

Volvamos a la carta inicial. Con Folio pude localizar la vigencia y abrir la página para comprobarla. También vimos cómo se comporta el sistema cuando falta evidencia y cuando el modelo no está disponible. La persona responsable mantiene la decisión final. Mi siguiente paso sería reunir preguntas revisadas por especialistas, comparar la búsqueda léxica con una recuperación semántica y medir los errores de contexto antes de considerar documentos reales. Para reproducir lo mostrado quedan el índice generado desde el ejemplo, las matrices y el respaldo del ensayo.

## Diapositivas

| N.º | Idea | Evidencia |
|---|---|---|
| 1 | Una carta requiere una fuente | Pregunta inicial |
| 2 | La cita se verifica | Página 1 |
| 3 | Dos momentos de trabajo | D-01 y D-02 |
| 4 | Selección controlada | D-03 y D-04 |
| 5 | Riesgos y límites | R-01, R-02 y R-03 |
| 6 | Demostración en vivo | P-01 a P-07 |
| 7 | Cierre | Validación humana |
