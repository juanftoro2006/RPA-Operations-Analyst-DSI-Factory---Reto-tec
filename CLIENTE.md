# Comunicación

## 3a. Escalamiento a la Dirección de Operaciones de Producto (7:50)

Necesito que liberes o aumentes la memoria de ec2-prod-rpa-03 y relances bot_radicacion_eps hoy en la mañana. Es urgente: el Cliente A (Elite) tiene 1.030 facturas sin radicar y cierra el miércoles 21; si no, se le corre un mes.
Causa: el kernel mató el proceso por falta de memoria a las 02:31 UTC del 17, 18 y 19 (worker-1 en 15,5 de 16 GB).
Orden: primero la memoria y luego la ejecución, sin esperar a la corrida de las 02:00 UTC. Si se relanza sin eso, se vuelve a caer.
Ya se radicaron 812. Al ritmo del log, unas 36 por minuto, las 1.030 pendientes salen en cerca de 30 minutos.
¿A qué hora queda hecho? Se lo informo al cliente a las 8:00.
Pregunta corta: ¿autorizaciones corre en el mismo servidor? Desde el 17 se volvió el doble de lenta.

## 3b. Respuesta a la coordinadora del cliente (8:00)

## 3c. 