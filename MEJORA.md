# Mejora: supervisor personal de alertas

## Qué encontré

Las fallas pasan en silencio. El bot de radicación murió el viernes 16 a las 9:31 p. m. y se supo el lunes 19 a las 7:30 a. m.: 58 horas después.
El log avisó memoria al 91% a las 9:14 p. m., 17 minutos antes, y nadie lo vio.
No es solo radicación: autorizaciones duplicó su duración con 100% de éxito, la DLQ de facturación acumuló 3.200 mensajes, informes falla desde el 14 y el log guarda datos de pacientes en texto plano.

## Por qué este y no otro

Cada problema de los anexos se volvió incidente porque nadie se enteró a tiempo: con un aviso temprano, la memoria, el NIT y la plantilla se habrían podido atender el mismo día.
Es un solo problema operativo, no varios: falta quien mire.
Y está dentro de lo que operación puede hacer: no toca el código de los bots ni la infraestructura, que según el Anexo C no son nuestros.

## Qué hice

`supervisor_alertas.py` revisa 6 señales (memoria sobre 90%, cola con mensajes y 0 consumidores, DLQ con más de 100, duración +50%, días con fallas y datos de pacientes en el log) y las agrupa en una sola entrada por bot.
Ordena por el nivel de servicio (Elite P1 a Standby P4) y, con la misma prioridad, primero el bot con más tipos de señal. Termina con código 1 si hay un P1, para poder programarlo.
Los datos de pacientes solo se cuentan por hora, nunca se muestran. Reutiliza los lectores de `resumen_turno.py` sin modificarlo.

## Cómo comprobé que funciona

10 pruebas con datos inventados: por ejemplo, 89% de memoria no alerta, una DLQ pequeña sin consumidores no alerta, kardex el fin de semana no alerta y la salida no trae nombre, documento ni diagnóstico.
Lo corrí sobre los anexos reales (`SALIDA_SUPERVISOR.txt`) y coincide con mi diagnóstico: radicación P1 primero, autorizaciones P1, facturación P2, informes P3 y kardex sin alertas.
Al revisar encontré dos huecos y los corregí: informes salía "sin alertas" aunque fallaba a diario, y autorizaciones salía antes que radicación.

## Qué le falta

En producción: correr cada 5 minutos en un servidor aparte (nunca en ec2-prod-rpa-03, porque caería con el bot), leer RabbitMQ, el log y el tablero en vivo, avisar al canal de turno y dejar una señal de "estoy vivo" para vigilar al vigilante.
Los umbrales (90%, +50%, 100) son supuestos a confirmar con Dirección; apagar DEBUG en producción es un ticket al RPA Developer; y el siguiente paso es un agente de IA que reciba solo este reporte enmascarado y redacte el aviso al cliente, que una persona revisa antes de enviar.
