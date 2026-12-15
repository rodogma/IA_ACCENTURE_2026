# Ficha de Diseño Funcional

## 1. Problema de negocio

Los profesionales de la empresa necesitan consultar documentos
relacionados con concesiones, contratos, oficios e informes técnicos.
Actualmente, el sistema documental presenta lentitud en la búsqueda
y recuperación de información.
Cada búsqueda puede tardar aproximadamente 10 minutos (estimación),
afectando la productividad de los trabajadores.
Se espera reducir el tiempo de búsqueda de información a menos
de un minuto y facilitar el acceso a las fuentes documentales.

## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales

- RF-01: Cargar e indexar PDF con texto seleccionable. Los escaneos que requieren reconocimiento óptico de caracteres (OCR) quedan fuera del MVP.
- RF-02: Buscar documentos por nombre, palabras clave o contenido.
- RF-03: Realizar consultas en lenguaje natural.
- RF-04: Cuando la respuesta tenga respaldo, citar el documento y la página de origen. Si falta evidencia, informar de ello y devolver una lista de fuentes vacía.
- RF-05: Ejecutar el sistema mediante Docker.
- RF-06: Clasificar documentos por fecha, categoría y concesionaria.
- RF-07: Integrar el sistema documental actual de la empresa.
- RF-08: Administrar usuarios y permisos de acceso.

### Requerimientos no funcionales

- RNF-01: Entregar resultados en menos de 3 segundos en 9 de cada 10 búsquedas de prueba.
- RNF-02: Responder en menos de 10 segundos en 9 de cada 10 consultas de prueba.
- RNF-03: Identificar correctamente la fuente en 9 de cada 10 respuestas de prueba.
- RNF-04: Indexar 100 documentos PDF de prueba.
- RNF-05: Ejecutar el sistema con Docker en menos de 10 minutos siguiendo el README.

### Alcance

Imprescindible: RF-01, RF-02, RF-03, RF-04, RF-05
Deseable: RF-06
Fuera de alcance: RF-07, RF-08

El presupuesto de desarrollo es de 10 horas.
Los requerimientos imprescindibles consumen 9,5 horas.
Se reservan 6 horas para pruebas y documentación y 4 horas
para imprevistos.
RF-06 queda fuera del MVP actual por falta de tiempo.

## 3. Arquitectura de la solución

Diagrama: docs/diagrama_arquitectura.png

- Modelo: Gemini mediante API, con la clave almacenada en el archivo .env.
- Vector store: Chroma persistido en la carpeta indice/.
- Orquestación: LangChain para recuperar información y generar respuestas con citas.
- Exposición: FastAPI con endpoints de carga, búsqueda y consulta.
- Empaquetado: Docker con volúmenes persistentes para documentos e índice.

## 4. Criterios de aceptación

Para las pruebas, generar 100 PDF de texto de dos páginas, numerados de 001 a 100.
La primera página lleva el título «Contrato NNN» y la segunda contiene únicamente
«El plazo de inspección del tramo NNN es de N días», donde N es el número sin
ceros iniciales. Usar nombres como contrato-007.pdf y un índice inicialmente vacío.
Los tiempos se miden desde el envío de cada solicitud hasta recibir el cuerpo completo.

- CA-01 (RF-01): Subir "contrato-007.pdf" a POST /documentos, reiniciar el servicio y comprobar que GET /busquedas?q=007 devuelve el archivo sin volver a cargarlo.
- CA-02 (RF-02): Con los 100 PDF indexados, buscar por separado "contrato-007.pdf", "inspección" y "tramo 007" en GET /busquedas con el parámetro q. El archivo contrato-007.pdf debe aparecer en los tres conjuntos de resultados, contando todas las páginas.
- CA-03 (RF-03): Enviar a POST /consultas el JSON {"pregunta":"¿Cuál es el plazo de inspección del tramo 007?"}. Debe responder HTTP 200 y el campo "respuesta" debe incluir "7 días".
- CA-04 (RF-04): Preguntar por el plazo de inspección del tramo 007 en POST /consultas y comprobar que "fuentes" incluye un objeto con "documento" igual a "contrato-007.pdf" y "pagina" igual a 2.
- CA-05 (RF-03): Con solo los 100 contratos indexados, preguntar "¿Cuál es el peaje del tramo 007?" en POST /consultas. Debe devolver HTTP 200, "respuesta" igual a "No encuentro esa información en los documentos." y "fuentes" igual a [].
- CA-06 (RF-05): Ejecutar "docker compose up --build -d" desde la raíz con la configuración del README y comprobar que GET /salud del contenedor devuelve HTTP 200 y {"estado":"ok"}.
- CA-07 (RNF-01): Con 100 PDF indexados, ejecutar 10 búsquedas consecutivas en GET /busquedas por "tramo NNN", de 001 a 010. En al menos 9 casos el archivo correspondiente debe aparecer en menos de 3 segundos.
- CA-08 (RNF-02): Con 100 PDF indexados, enviar a POST /consultas la pregunta "¿Cuál es el plazo de inspección del tramo NNN?" para los tramos 001 a 010, uno a la vez. Al menos 9 respuestas deben llegar con HTTP 200 y el plazo correcto en menos de 10 segundos.
- CA-09 (RNF-03): Preguntar en POST /consultas por el plazo de inspección de cada tramo del 001 al 010. En al menos 9 de las 10 respuestas la primera fuente debe ser "contrato-NNN.pdf" del tramo consultado, página 2.
- CA-10 (RNF-04): Cargar los 100 PDF en un índice vacío mediante POST /documentos. Buscar cada nombre exacto en GET /busquedas y comprobar que se recuperan los 100 nombres distintos sin omisiones.
- CA-11 (RNF-05): En un equipo con Docker y Git, sin imágenes ni volúmenes del proyecto y con clave disponible, iniciar el cronómetro al comenzar las instrucciones del README desde el repositorio clonado. GET /salud debe devolver HTTP 200 antes de 10 minutos.

## 5. Plan de construcción por hitos

Horas disponibles: 20 h
Margen de imprevistos: 4 h

- H1 (3.5 h): Exponer en FastAPI la carga de PDF, la indexación persistente y la búsqueda por nombre y contenido. Cubre: RF-01, RF-02, RNF-04. Se comprueba con: CA-01, CA-02, CA-10.
- H2 (2 h): Responder preguntas mediante recuperación documental y avisar cuando falte evidencia. Cubre: RF-03. Se comprueba con: CA-03, CA-05.
- H3 (1 h): Devolver el archivo y la página que respaldan cada respuesta. Cubre: RF-04. Se comprueba con: CA-04.
- H4 (3 h): Empaquetar la API con Docker Compose, montar el índice y verificar la ruta de salud. Cubre: RF-05. Se comprueba con: CA-06.
- H5 (6 h): Ejecutar las pruebas de tiempos y citas, documentar el arranque en limpio y ensayar la defensa con una consulta sin evidencia. Cubre: RNF-01, RNF-02, RNF-03, RNF-05. Se comprueba con: CA-07, CA-08, CA-09, CA-11.

La construcción ocupa 9,5 h de las 10 h presupuestadas. Con las 6 h de pruebas,
documentación y defensa, el plan suma 15,5 h y deja 0,5 h libres además del margen.
