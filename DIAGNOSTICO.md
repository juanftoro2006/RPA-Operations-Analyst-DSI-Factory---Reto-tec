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

El proceso inicia normal radicando 812 facturas, sin embargo el worker-1 del bot_radicacion consume casi toda la memoria del servidor 15.5 GB de 16 GB y el kernel mata el proceso. Como consecuencia, el supervisor de la operación reinicia el worker-1 y en 5 intentos falla por timeout de 30 s al conectar con la base de datos rpa-prod-db:5432; por consiguiente, el proceso termina con estado FAILED.  Por lo tanto el timeout es consecuencia y no causa; la conexión funcionó mientras se radicaban 812 facturas y el error solo aparece en los reinicios, luego de que el Kernel mató el worker-1.


## 3. Mismo incidente o independientes
| 
- 15-oct 10:04 UTC (05:04 Colombia): primera factura del Cliente B rechazada por NIT inválido; empieza a llenarse q.facturacion.electronica.dlq.

## 4. Lo que parece problema y no lo es, y lo que no lo parece y sí lo es

## 5. Cómo lo comprobé