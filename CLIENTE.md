# Comunicación

## 3a. Escalamiento a la Dirección de Operaciones de Producto (7:50)

Necesito que liberes la memoria de ec2-prod-rpa-03 y relances bot_radicacion_eps hoy en la mañana. Es urgente: el Cliente A (Elite) tiene 1.030 facturas sin radicar y cierra el miércoles 21; si no, se le corre un mes.
Causa: el kernel mató el proceso por falta de memoria el 17 a las 02:31 UTC (worker-1 en 15,5 de 16 GB), y el 18 y el 19 se repitió el mismo patrón.
Orden: primero la memoria y luego la ejecución, sin esperar a la corrida de las 02:00 UTC. Si se relanza sin eso, se vuelve a caer.
Ya se radicaron 812. Al ritmo normal del log, unas 36 por minuto antes de que se llenara la memoria, las 1.030 pendientes salen en cerca de 30 minutos.
¿A qué hora queda hecho? Se lo informo al cliente a las 8:00.
Pregunta corta: ¿autorizaciones corre en el mismo servidor? Desde el 17 se volvió el doble de lenta.

## 3b. Respuesta a la coordinadora de facturación (8:00)

Buenos días. Ya identificamos el problema y lo escalamos como prioridad máxima para que sus cuentas queden radicadas antes del cierre del miércoles 21.
Qué pasó: desde el viernes en la noche, el proceso automático que radica en el portal de la EPS se detuvo antes de terminar. Alcanzó a radicar 812 cuentas y quedan 1.030 pendientes. El área técnica está revisando por qué se detuvo, para que no se repita.
El área técnica ya tiene la solicitud para corregir la falla y volver a correr el proceso esta mañana.
Antes del mediodía le escribo con el avance, aunque todavía no esté resuelto.
Cuando quede listo, le confirmo que las 1.030 aparecen en el portal.
Quedo atento a cualquier pregunta.

## 3c. Reporte a la coordinadora (11:00)

Buenos días. Le comparto el avance y respondo sus dos preguntas.
Avance: el área técnica confirmó que hoy corrige la falla, aunque todavía no me da la hora. Apenas la tenga, se la paso.
Radicar a mano: por ahora no. Si su equipo radica y luego el proceso vuelve a correr, las mismas cuentas se pueden radicar dos veces.
Plan B: si a las 2:00 p. m. el proceso no ha corrido, coordino con el área técnica una lista exacta de cuentas para que sus dos personas las radiquen a mano, sin duplicar, y así proteger el cierre del miércoles.
Descuento: esa decisión no me corresponde. Ya le pasé su pregunta al área comercial, que maneja el contrato, y le responderán directamente.
A las 2:00 p. m. le escribo de nuevo, esté resuelto o no.

**Qué decidí solo:** no radicar a mano por ahora, la hora del plan B y la del próximo aviso, porque son decisiones operativas y reversibles.
**Qué consulté y a quién:** al área comercial, la pregunta del descuento; y al área técnica, cómo separar las cuentas pendientes si hay que radicar a mano.
**Por qué:** lo que toca el contrato o el funcionamiento del bot no me corresponde; lo que protege la operación del cliente mientras tanto, sí.
