# Triage y decisión

## 1. Prioridades

| Orden | Hallazgo | Prioridad | Nivel | Impacto | Plazo | Justificación |
|---|---|---|---|---|---|---|
| 1 | Radicación caída (Cliente A) | P1 | Elite | Bot detenido tres noches seguidas; 1.030 facturas en cola sin nadie que las procese; el equipo de facturación del cliente no puede trabajar | Cierre de facturación el miércoles 21: si no se radica antes, la cartera del cliente se corre un mes | Nivel más alto (supuesto por el orden del Anexo C) y proceso detenido por completo, con el cliente ya reclamando. Incluye la lentitud de autorizaciones como sospecha: mismo cliente y mismo día de inicio. |
| 2 | Facturas rechazadas por NIT (Cliente B) | P2 | Critical | 3.200 facturas apartadas en la cola de errores desde el 15; siguen llegando (la última, el 19 a las 11:58 UTC) | Sin fecha límite en los anexos; la confirmaría con el Cliente B | No es P1 porque Critical va después de Elite, el bot sigue trabajando y nadie del cliente está parado. Hay que corregir el NIT; no sé si le toca al Cliente B o al RPA Developer, y lo preguntaría a los dos |
| 3 | Informes internos sin plantilla (DSI) | P3 | Standard | 18 informes internos sin generar desde el 14; no afecta a ningún cliente | Sin fecha límite en los anexos | Es interno de DSI y de nivel Standard. Se atiende después de los dos incidentes con clientes. Falta la plantilla resumen_v2; el arreglo le toca al RPA Developer, porque el equipo de operación no modifica código (Anexo C, parte 5) |

## 2. Plan de las primeras dos horas

No asigno una hora fija a cada paso: trabajo por urgencia. Las únicas horas fijas son los dos hitos que marca el enunciado (7:50 y 8:00).

Al llegar a las 7:30 confirmo lo que muestran los anexos: la radicación sigue caída, la memoria del servidor sigue llena y la cola sigue en 1.030. Con eso tengo claros el P1, el P2 y el P3.

1. **P1, radicación (Cliente A):**
   - Le confirmo a la coordinadora que recibí su mensaje urgente y que estoy en ello.
   - A las 7:50 escalo a la Dirección de Operaciones de Producto para que reinicie el bot con la memoria liberada, como medida temporal, y se investigue por qué crece. Lo atiendo como caso Elite. Le pregunto también si autorizaciones corre en el mismo servidor.
   - Si en 30 minutos la Dirección no responde, escalo al líder técnico.
   - A las 8:00 le respondo a la coordinadora en el mismo hilo con lo que sé: qué pasó, qué se está haciendo y cuándo le vuelvo a escribir, aunque no esté resuelto.
   - Cuando la Dirección actúe, compruebo que el bot arrancó, que la cola tiene consumidor y que las 1.030 empiezan a bajar.

2. **P2, facturas rechazadas por NIT (Cliente B):**
   - Le informo al Cliente B que el NIT del prestador no coincide con el registrado ante la EPS y le pido confirmar cuál es el correcto.
   - Abro ticket al RPA Developer para que revise y corrija el dato.
   - No reproceso las 3.200 facturas hasta que el NIT esté corregido.

3. **P3, informes internos:**
   - Abro ticket al RPA Developer para que restituya la plantilla resumen_v2 y se generen los informes pendientes desde el 14.

Cierro las dos horas dejando registro de lo hecho y de lo que queda pendiente con cada responsable.

## 3. Lo que no voy a hacer

1. **No modifico código.** Los cambios los hace el RPA Developer, previo ticket (Anexo C, parte 5).
2. **No toco el servidor ni aumento la memoria.** Eso le corresponde a la Dirección de Operaciones de Producto. Además, aumentar la memoria solo aplaza el problema: no sabemos por qué crece, y el proceso volvería a llenarla.
3. **No trato el timeout de la base de datos como un incidente aparte.** Es una consecuencia de la caída del bot de radicación: la conexión funcionó durante las 812 facturas que sí se procesaron.
4. **No atiendo el 0% del kardex.** Corresponde a sábado y domingo, días sin información que procesar. No es una falla.
5. **No reproceso las 3.200 facturas rechazadas.** Mientras el NIT no esté corregido, volverían a fallar. Cuando se corrija, se reprocesan por lotes.

## 4. La llamada que nadie contesta

Lo primero es no actuar por desesperación. El cierre es en dos días: es grave, pero no se resuelve esta madrugada a cualquier costo.

### Qué haría

1. Cambiar de canal. Si el correo o el chat no funcionaron, llamo o escribo por WhatsApp al desarrollador, al líder técnico y a la Dirección de Operaciones, y vuelvo a intentarlo cada hora.
2. Mantener el registro actualizado con cada intento: a quién, por qué canal y a qué hora.
3. A primera hora, avisarle al cliente con honestidad: el bot sigue caído, qué se está haciendo y que el cierre está en riesgo, para que pueda prepararse. No espero a que pregunte.

### Qué no haría bajo ninguna circunstancia

1. Usar credenciales o accesos de otra persona, ni validar o aprobar nada en su nombre. Suplantar a alguien no es correcto en ningún caso.
2. Modificar código o lanzar ejecuciones. No está bajo mi responsabilidad; solo lo haría con entrenamiento y autorización por escrito, y a las 3 AM esa autorización no existe.
3. Repetir o improvisar variantes del workaround del runbook que ya falló.
4. Prometerle al cliente una hora de solución que no controlo, ni decirle que está resuelto si no lo está.

### Qué dejaría registrado

1. Línea de tiempo de la noche: el estado del bot, qué se intentó (el workaround) y con qué resultado.
2. Cada contacto: a quién, por qué canal, a qué hora y si respondió.
3. Estado de la cola e impacto en el cierre del cliente.
4. El siguiente paso y su responsable, para que quien reciba el turno actúe de inmediato sin rehacer el análisis.
