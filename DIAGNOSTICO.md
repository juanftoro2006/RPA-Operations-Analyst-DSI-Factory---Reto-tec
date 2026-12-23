# Diagnóstico

## 1. ¿Qué pasó?

**Resumen:** Desde la noche del 16 de octubre (hora Colombia), el bot de radicación del Cliente A falla en cada ejecución. El proceso worker-1 consume 15,5 de los 16 GB del servidor y el sistema lo mata; la primera noche alcanzó a radicar 812 de 1.842. No se sabe aún por qué crece la memoria.

**Impacto:** al corte del lunes 19 (07:20 hora Colombia) hay 1.030 facturas del Cliente A en cola sin radicar; el cierre de facturación es el miércoles 21 de octubre. No sé si hay facturas de los días 17 y 18 que aún no llegaron a la cola; lo confirmaría con la coordinadora y con la Dirección de Operaciones.

| UTC | Colombia (UTC−5) | Qué pasó | Fuente |
|---|---|---|---|
| 17-oct 01:50 | 16-oct 20:50 | Arranca el bot de radicación con 1.842 facturas | Anexo A |
| 17-oct 02:14 a 02:29 | 16-oct 21:14 a 21:29 | Memoria del servidor sube de 91% a 99%; el ritmo cae de 38 a 11 por minuto | Anexo A |
| 17-oct 02:26 | 16-oct 21:26 | Última marca de avance: 812 radicadas | Anexo A |
| 17-oct 02:31 | 16-oct 21:31 | El kernel mata el proceso de worker-1 (15,5 de 16 GB) | Anexo A |
| 17-oct 02:31 a 03:02 | 16-oct 21:31 a 22:02 | 5 reinicios fallan por: timeout (30 s) al conectar con la base de datos rpa-prod-db:5432 | Anexo A |
| 17-oct 03:02 | 16-oct 22:02 | FATAL: bot detenido. 812 de 1.842 radicadas | Anexo A |
| 18 y 19-oct (madrugada) | 17 y 18-oct (noche) | Mismo patrón; no completa ninguna ejecución | Anexo A (nota), Anexo B |
| 19-oct 12:15 | 19-oct 07:15 | Correo urgente de la coordinadora del Cliente A | Anexo C |
| 19-oct 12:20 | 19-oct 07:20 | Cola de radicación: 1.030 en espera, 0 consumidores | Anexo C |
| 19-oct 12:30 | 19-oct 07:30 | Llego a mi turno | Enunciado |

## 2. Causa raíz

El proceso inicia normal radicando 812 facturas, sin embargo el worker-1 del bot_radicacion consume casi toda la memoria del servidor 15,5 GB de 16 GB y el kernel mata el proceso. Como consecuencia, el supervisor de la operación reinicia el worker-1 y en 5 intentos falla por timeout de 30 s al conectar con la base de datos rpa-prod-db:5432; por consiguiente, el proceso termina con estado FAILED.  Por lo tanto el timeout es consecuencia y no causa; la conexión funcionó mientras se radicaban 812 facturas y el error solo aparece en los reinicios, luego de que el kernel mató el worker-1.

## 3. Hallazgos: mismo incidente o independientes

### Bloque 1: el servidor se quedó sin memoria (desde el 17 de octubre; fechas del tablero, en UTC)

Es un solo incidente que se ve de varias formas:

- **El bot de radicación del Cliente A falló tres noches seguidas (17, 18 y 19).** El tablero lo marca en 0% los tres días y el log muestra el mismo patrón cada noche. No son tres fallas distintas: es la misma repitiéndose.
- **Hay 1.030 facturas esperando en la cola sin que nadie las procese.** Es lo que quedó pendiente la primera noche (1.842 − 812). Que el número siga igual el 19 confirma que las otras dos noches no se radicó nada.
- **El portal de la EPS respondió lento esa noche (8,4 s, cuando lo normal es 1,2 s).** Ocurrió cuando el servidor ya estaba al 96% de memoria. Lo incluyo como síntoma, con una duda: no sé si lo causó el servidor o el propio portal.
- **El bot de autorizaciones del Cliente A tarda el doble desde el 17 (de 22 a 44 minutos).** Lo agrupo aquí porque empieza el mismo día y es del mismo cliente. No sé si corre en el mismo servidor; lo confirmaría con la Dirección de Operaciones de Producto.

**Por qué es un solo incidente:** todo empieza el mismo día y todo sale del mismo servidor sin memoria.

### Bloque 2: facturas rechazadas por NIT (desde el 15 de octubre)

Es un incidente distinto al del bloque 1:

- **El bot de facturación electrónica del Cliente B aparece con 92% de éxito desde el 15.** Cada día falla 1 de sus 12 ejecuciones.
- **Hay 3.200 facturas del Cliente B apartadas en una cola de errores (DLQ) y nadie las está procesando.** Todas tienen el mismo error: el NIT del prestador no coincide con el que tiene registrado la EPS. La primera llegó el 15 a las 10:04 UTC y la última el 19.
- **La cola normal de facturación sí funciona:** tiene 2 consumidores y su mensaje más antiguo es de hace 3 minutos. El bot está vivo; lo que falla son los datos.

**Por qué es independiente:** es otro cliente (B), otra cola, empezó dos días antes que el problema de memoria (el 15, no el 17) y el error es de un dato (el NIT), no del servidor.

**Lo que no sé:** por qué cambió o quedó mal el NIT. Lo preguntaría al Cliente B y al RPA Developer.

### Bloque 3: informes internos sin plantilla (desde el 14 de octubre)

Es un tercer incidente, independiente de los otros dos:

- **El bot de informes internos de DSI falló el 14 y luego todos los días desde el 16.** Solo el 13 y el 15 terminó bien. Cuando falla dura 2 minutos en vez de 4: se cae al empezar.
- **Hay 18 informes apartados en una cola de errores (DLQ) y nadie los está procesando.** El error es siempre el mismo: no encuentra la plantilla "resumen_v2". Los informes de la muestra (días 14, 16 y 17) coinciden con los días en que falló.

**Por qué es independiente:** es un bot interno de DSI, no de un cliente; empezó el 14, antes que los otros dos bloques; y el error es una plantilla que falta, no el servidor ni un dato de facturación.

**Lo que no sé:** por qué falta la plantilla y por qué el 15 sí funcionó. Lo preguntaría al RPA Developer.

### Fuera de los bloques: el kardex no es un incidente

- **El bot de kardex del Cliente C aparece en 0% el 17 y el 18.** Pero corre de lunes a viernes, y esos días fueron sábado y domingo. El mismo tablero dice que no se esperaba ninguna ejecución (0 esperadas).
- **El lunes 19 volvió a correr bien (100%) y su cola está vacía, con 1 consumidor.**

**Por qué no es un incidente:** el 0% sale de dividir entre cero ejecuciones esperadas, no de una falla. El tablero lo pinta como problema, pero el bot hizo exactamente lo que debía.

## 4. Lo que parece problema y no lo es, y lo que no lo parece y sí lo es

### Parece un problema y no lo es

- **El kardex del Cliente C en 0% el 17 y el 18.** Esos días fueron sábado y domingo y el bot solo corre de lunes a viernes. El tablero dice que no se esperaba ninguna ejecución; el 0% sale de dividir entre cero, no de una falla.
- **El error de conexión con la base de datos.** Es lo que más se repite en el log (cerca de 200 líneas) y parece la causa. No lo es: la conexión funcionó durante las 812 facturas y el error solo aparece después de que el servidor se quedó sin memoria (ver sección 2).

### No parece un problema y sí lo es

- **El bot de autorizaciones del Cliente A marca 100% de éxito, pero tarda el doble.** Pasó de 22 minutos a 38, 41 y 44 desde el 17. Su cola tiene 268 solicitudes esperando y la más antigua lleva 1 hora y 12 minutos. Termina bien, pero cada vez más lento, y es un cliente Elite.
- **El bot de radicación muestra una duración normal (71 a 73 minutos) aunque está fallando.** El tablero mide desde que arranca hasta que se detiene, no hasta que termina bien. Quien mire solo la duración no ve que algo va mal.
- **El 92% de la facturación electrónica parece un detalle menor.** Ese número cuenta ejecuciones (11 de 12), no facturas. Detrás de esa ejecución que falla cada día hay 3.200 facturas del Cliente B apartadas, y es un cliente Critical.

## 5. Cómo lo comprobé

### Causa raíz: el servidor se quedó sin memoria

- **Hipótesis inicial:** la base de datos se cayó, porque el error que más se repite en el log, es el de conexión a rpa-prod-db.
- **Cómo la puse a prueba:** ordené el log por hora y miré qué pasó primero.
  - La memoria sube antes de cualquier error: 91% a las 02:14, 96% a las 02:22 y 99% a las 02:29 UTC.
  - A las 02:31:14 el sistema mata el proceso del worker-1 por falta de memoria.
  - El primer error de conexión a la base de datos aparece 8 segundos después, a las 02:31:22, ya en el reinicio.
- **Qué salió:** la hipótesis de la base de datos se cae. Si la base de datos fuera la causa, el error habría aparecido antes y las 812 facturas no se habrían radicado. La causa es la memoria.
- **Prueba cruzada:** el log dice 812 de 1.842 facturas radicadas. 1.842 − 812 = 1.030, que es justo lo que tiene la cola de radicación en el Anexo C. Los tres anexos cuentan la misma historia.

### Otro hallazgo: el NIT inválido no tiene que ver con la radicación

- **Hipótesis inicial:** las facturas rechazadas por NIT inválido eran parte del mismo problema de radicación, porque las dos cosas son de facturas y fallaron la misma semana.
- **Cómo la puse a prueba:** comparé los dos casos en cuatro puntos.
  - **Cliente:** el NIT es del Cliente B; la radicación es del Cliente A.
  - **Cola:** las facturas del NIT están en q.facturacion.electronica.dlq; las de radicación, en q.radicacion.eps.
  - **Fecha:** el primer rechazo por NIT es del 15 a las 10:04 UTC; la radicación falla desde el 17.
  - **Error:** en el log de radicación no aparece ningún error de NIT; solo memoria y conexión.
  - **Qué salió:** la hipótesis se cae. Además, la cola normal de facturación sigue trabajando (2 consumidores, mensaje más antiguo de hace 3 minutos): el bot está vivo y lo que falla es un dato. Es un incidente aparte.
  