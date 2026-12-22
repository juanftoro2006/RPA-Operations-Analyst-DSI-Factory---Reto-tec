# Formato de los anexos (datos inventados)

Este archivo describe la estructura de los anexos con datos FALSOS.
Los anexos reales están en anexos/ y nadie más que Juan los abre.

## Anexo A: log

Formato de cada línea:
AAAA-MM-DD HH:MM:SS UTC NIVEL [componente] mensaje

- NIVEL puede ser DEBUG, INFO, WARN, ERROR o FATAL, relleno con espacios.
- Las líneas vienen ordenadas por hora, de la más temprana a la más tardía.
- Algunas líneas DEBUG traen datos de pacientes como clave=valor:
  paciente_id (documento), nombre (entre comillas) y dx (diagnóstico).

Ejemplos:
2026-10-17 01:50:02 UTC INFO  [scheduler] Disparando ejecucion programada bot_radicacion_eps run_id=8841
2026-10-17 02:31:14 UTC ERROR [kernel] Out of memory: Killed process 20614 (python3) total-vm:15914208kB anon-rss:15502112kB
2026-10-17 02:09:44 UTC DEBUG [worker-1] payload=FE-00001 paciente_id=12345678 nombre="PEDRO PRUEBA FALSO" dx=Z00.0 valor=100000

## Anexo B: tablero de ejecuciones (CSV)

Separado por comas, con encabezado. Una fila por bot y por día.
Empieza con un bloque de líneas con # y una línea vacía antes del encabezado.
Columnas: bot, cliente, nivel_servicio, schedule_esperado, fecha,
ejecuciones_esperadas, ejecuciones_ok, ejecuciones_error,
tasa_exito, duracion_promedio_min

- tasa_exito viene como texto con %, por ejemplo "92%".
- duracion_promedio_min es minutos por ejecución.
- Hay días con ejecuciones_esperadas = 0 y tasa_exito = 0%:
  no se esperaba ejecución, no es falla.

Ejemplos (inventados):
bot,cliente,nivel_servicio,schedule_esperado,fecha,ejecuciones_esperadas,ejecuciones_ok,ejecuciones_error,tasa_exito,duracion_promedio_min
bot_prueba,Cliente X,Elite,diario 02:00,2026-10-13,1,1,0,100%,20
bot_prueba,Cliente X,Elite,diario 02:00,2026-10-14,1,0,1,0%,35
bot_prueba,Cliente X,Elite,diario 02:00,2026-10-15,0,0,0,0%,0

## Anexo C: estado de colas (texto, no CSV)

Tiene encabezado con #, y tres partes marcadas con "== PARTE N ==".
Solo interesa la PARTE 1 (tabla de colas). Las partes 2 y 3 son muestras.

Columnas separadas por espacios: cola, mensajes_listos, sin_confirmar,
consumidores, edad_mensaje_mas_antiguo.

- La edad trae espacios ("2 dias 9 horas") o "-" si no hay mensajes.
- Una cola cuyo nombre termina en .dlq es dead-letter; las demás son de trabajo.

Ejemplo (inventado):
== PARTE 1 · ESTADO DE COLAS ==

cola                    mensajes_listos  sin_confirmar  consumidores  edad_mensaje_mas_antiguo
q.prueba                            50              0             0   3 horas
q.prueba.ok                          5              1             2   2 minutos
q.prueba.dlq                       150              0             0   1 dia 2 horas
q.otra.dlq                          10              0             0   4 horas

== PARTE 2 · MUESTRA ==

## Líneas de memoria en el Anexo A

Líneas WARN del componente [host-monitor]. En el anexo solo trae memoria,
pero se filtra por el texto "Uso de memoria" por si aparece otra métrica.

Formato del mensaje:
Uso de memoria en <servidor>: NN% (X.X GB / Y GB)

- El porcentaje viene entero en el anexo, pero puede traer decimales.

Ejemplos (inventados):
2026-01-05 10:00:00 UTC WARN [host-monitor] Uso de memoria en servidor-prueba-01: 88% (7.0 GB / 8 GB)
2026-01-05 10:07:30 UTC WARN [host-monitor] Uso de memoria en servidor-prueba-01: 93% (7.4 GB / 8 GB)
