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

- RF-01: Cargar e indexar documentos PDF.
- RF-02: Buscar documentos por nombre, palabras clave o contenido.
- RF-03: Realizar consultas en lenguaje natural.
- RF-04: Entregar respuestas indicando documento y página de origen.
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

[PENDIENTE: se completa en el Bloque 34]

## 5. Plan de construcción por hitos

[PENDIENTE: se completa en el Bloque 34]