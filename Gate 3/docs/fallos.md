# Controles negativos

Pruebas realizadas sobre copias temporales. Se mantuvieron intactos el corpus y las fuentes originales.

| Cambio inducido | Comprobación | Resultado observado |
|---|---|---|
| Cambiar 42 pruebas por 41 en el guion | medir_guion.revisar | Falló la regla de cifras |
| Modificar la interfaz sin regenerar el respaldo | ensayo_demo.comprobar | La huella dejó de coincidir |
| Incluir una asignación ficticia de clave | test_archivos y decisión de la rúbrica con el resto de fuentes simuladas como correctas | Falló el escáner y NC-4 impidió aprobar |

La ejecución en una copia limpia pasó tras aislar los temporales de Windows. Se verificaron los cuatro botones de consulta en Edge. Quedan pendientes el despliegue con Docker, el ensayo ante otra persona y la defensa en vivo.
