# Bitácora

## Herramienta de IA y forma de uso

Usé dos herramientas, con roles separados:
- Claude Code (Sonnet 5.5), como agente con acceso al repositorio: escribió el código y las pruebas de las Partes 4 y 5, con las reglas de CLAUDE.md y sin acceso a anexos/.
- Un chat de Claude, en la app Claude Duet: para entender el enunciado, discutir la evidencia de los anexos y ayudarme a presentar los informes por bloques. No tocó el repositorio.
Los registros de ambas están en ia/sesiones/.

## Qué le delegué y cómo lo dividí

Dividí el trabajo en tres manos:
- Al chat: entender cada parte del enunciado, discutir la evidencia de los anexos y ayudarme a presentar DIAGNOSTICO, TRIAGE, CLIENTE y MEJORA, un bloque a la vez. Las conclusiones y prioridades las decidí yo.
- A Claude Code: el código y las pruebas. Antes de delegar, escribí yo (con guía del chat) ia/formato_anexos.md, con la estructura de cada anexo y datos falsos: es lo único que Code vio de los anexos. Parte 4 en un encargo con las 5 tareas; Parte 5 en rondas (primera versión, luego la sexta señal, luego el orden), revisando cada entrega antes de pedir la siguiente.
- A mí: correr todo sobre los anexos reales y hacer los commits.

## Cómo verifiqué cada entrega

- Informes: cada conclusión la contrasté con la línea del anexo que la sostiene antes de escribirla. Por ejemplo, revisé en el enunciado qué día de la semana era el 17 y comprobé que 1842 − 812 = 1030 cuadra con los mensajes de q.radicacion.eps.
- Parte 4: hice las cuentas a mano antes de correr el script (autorizaciones de 22 a 44 min, 13 días con tasa baja, 2 colas con problema) y las comparé con SALIDA.txt. El enmascaramiento lo revisé con Ctrl+F contra los datos originales.
- Parte 5: escribí la salida que esperaba según mi diagnóstico y la comparé con SALIDA_SUPERVISOR.txt; busqué nombre, documento y diagnóstico en la salida, sin resultados.
- En cada ronda corrí todas las pruebas, también las viejas, y antes de cada commit revisé con git status que no fuera nada de anexos/.

## Qué me entregó mal y cómo me di cuenta

- El error fue mío: le pegué al chat líneas de los anexos, incluida una del log DEBUG con datos de un paciente. En ia/sesiones esos datos van enmascarados. De ahí sale la regla 2.
- El chat calculó mal cuánto tardó en saberse la caída: dijo 34 horas. Al contar del viernes 9:31 p. m. al lunes 7:30 a. m. eran 58, y cuadró con la edad de la cola (2 días 9 horas). Lo corregí antes de escribir MEJORA.md.
- El primer encargo del supervisor, redactado con el chat, tenía un hueco: con 5 señales, informes salía "sin alertas" aunque fallaba a diario. Lo vi al comparar la salida esperada con el Anexo B y agregué la señal de días con fallas.
- La primera versión ordenaba por nombre dentro de la misma prioridad, y autorizaciones salía antes que radicación, contra mi TRIAGE. Lo vi en la corrida real y pedí ordenar por tipos de señal distintos.
- Lo que sí funcionó: Code paró y preguntó por el formato de las líneas de memoria, en vez de inventarlo.

## Qué decidí sin consultarle

- El límite de la llamada de las 3 a. m.: nada de código ni ejecuciones sin autorización escrita, y nunca usar credenciales ajenas ni hacerme pasar por otro.
- El plan de las dos primeras horas va por urgencia, sin hora fija por paso: solo los hitos de las 7:50 y las 8:00 y el escalamiento a los 30 minutos.
- En la respuesta a la coordinadora cambié el próximo aviso de "10:00" a "antes del mediodía", para que cuadrara con el reporte de las 11:00.
- Que al cliente se le dice el hecho y no una causa sin confirmar: la memoria llena explica cómo murió el bot, no por qué.
- Ir más allá de un chequeo suelto en la Parte 5 y construir el supervisor en archivos nuevos, sin tocar lo ya entregado.
- Correr yo, y solo yo, todo sobre los anexos reales.

## Tres reglas

1. Al agente se le delega lo que se puede comprobar: detectar, contar, alertar, escribir código con datos falsos y redactar borradores. Las prioridades y las decisiones las toma una persona.
2. Nunca recibe datos crudos de pacientes (nombres, documentos, direcciones, diagnósticos ni historias clínicas), y nunca actúa solo en producción: no reinicia, no reprocesa, no le escribe al cliente sin revisión. No es negociable.
3. Antes de actuar sobre lo que entregó, verifico de dónde salieron los datos, que el resultado coincida con lo que yo esperaba según la fuente, que el formato sea el pedido y qué dejó por fuera.

## Tiempo y revisión final

- El enunciado estima 5 horas. No llevé la cuenta exacta: por las horas del registro del chat fueron cerca de 19 horas de trabajo con él, más el tiempo con Claude Code y revisando solo, así que más de 20 horas, unas cuatro veces lo estimado. Lo dediqué a entender cada anexo antes de escribir. No dejé partes por fuera.
- Revisión final (22-dic en la noche) con el chat: señaló inconsistencias de fechas y redacción en los informes, y las correcciones las apliqué yo. CLAUDE.md lo completé al final con las reglas que antes iban en cada encargo. Esa conversación no está en ia/sesiones porque fue después de exportarla.
