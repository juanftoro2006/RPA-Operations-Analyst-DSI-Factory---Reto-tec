 ▐▛███▜▌   Claude Code v2.1.119
▝▜█████▛▘  claude-sonnet-5-5 · API Usage Billing
  ▘▘ ▝▝    C:\PROYECTOS\DSI_Factory

❯ <ide_opened_file>The user opened the file                                     
  c:\PROYECTOS\DSI_Factory\resumen_turno.py in the IDE. This may or may not be  
  related to the current task.</ide_opened_file>                                

❯                                                                               
                                                                                
  <pasted_content id="0bd7">                                                    
  Tarea: Parte 5 del reto. Crea un "supervisor personal de alertas" en archivos 
   NUEVOS.                                                                      
                                                                                
  ANTES DE EMPEZAR                                                              
  - Lee CLAUDE.md, ia/formato_anexos.md y resumen_turno.py.                     
  - NO abras nada de la carpeta anexos/. Trabaja solo con el formato y datos    
  inventados.                                                                   
                                                                                
  ARCHIVOS A CREAR (solo estos)                                                 
  - supervisor_alertas.py                                                       
  - test_supervisor_alertas.py                                                  
                                                                                
  PROHIBIDO                                                                     
  - Modificar resumen_turno.py, test_resumen_turno.py o cualquier .md           
  existente.                                                                    
  - Instalar paquetes: solo biblioteca estándar.                                
  - Hacer commit.                                                               
  - Inventar formatos: si algo de ia/formato_anexos.md no está claro, para y    
  pregúntame.                                                                   
                                                                                
  REUTILIZAR                                                                    
  - Haz "import resumen_turno" y usa sus lectores (log, tablero, colas). No     
  copies su código.                                                             
  - Si falta una función que necesitas, escríbela en el archivo nuevo y dímelo. 
                                                                                
  LAS 5 SEÑALES                                                                 
  1. Memoria: líneas WARN de [host-monitor] con uso de memoria >= 90%. Muestra  
  la primera hora en que pasó del 90% (UTC y Colombia, UTC-5) y el máximo       
  alcanzado. El 90% es SUPUESTO: ponlo en una constante con comentario          
  "supuesto a confirmar con Dirección".                                         
  2. Cola sin consumidores: colas de trabajo (las que NO terminan en .dlq) con  
  mensajes_listos > 0 y consumidores = 0.                                       
  3. Dead-letter: colas .dlq con más de 100 mensajes. Una .dlq con 0            
  consumidores NO es alerta por sí sola.                                        
  4. Duración: bots cuya duración promedio del último día sube más de 50%       
  frente al promedio de sus primeros tres días. Ignora los días con             
  ejecuciones_esperadas = 0.                                                    
  5. Datos sensibles: líneas del log con paciente_id=, nombre= o dx=. Solo      
  informa cuántas líneas y a qué horas. NUNCA muestres el valor, ni             
  enmascarado.                                                                  
                                                                                
  AGRUPAR POR BOT (lo más importante)                                           
  - Una sola entrada por bot, con todas sus señales debajo. No una alerta por   
  señal.                                                                        
  - Relación cola -> bot en un diccionario explícito, con comentario "supuesto: 
   el nombre de la cola corresponde al bot":                                    
    q.radicacion.eps -> bot_radicacion_eps                                      
    q.facturacion.electronica y q.facturacion.electronica.dlq ->                
  bot_facturacion_electronica                                                   
    q.autorizaciones -> bot_autorizaciones                                      
    q.kardex -> bot_kardex_medicamentos                                         
    q.informes.internos.dlq -> bot_informes_internos                            
  - El log del Anexo A pertenece a bot_radicacion_eps.                          
  - Prioridad según nivel_servicio del Anexo B: Elite = P1, Critical = P2,      
  Standard = P3, Standby = P4.                                                  
  - Ordena la salida de P1 a P4. Al final, una línea con los bots sin alertas.  
  - Código de salida: 1 si hay algún P1, 0 si no.                               
                                                                                
  PRUEBAS (unittest, datos inventados, mínimo 6)                                
  1. Memoria: 89% no alerta; 91% sí, con la hora correcta en UTC y Colombia.    
  2. Una .dlq con 0 consumidores y menos de 100 mensajes no genera alerta.      
  3. Un bot con ejecuciones_esperadas = 0 el fin de semana no genera alerta de  
  duración.                                                                     
  4. La salida de datos sensibles no contiene ningún nombre, documento ni       
  diagnóstico (ni completo ni parcial).                                         
  5. Tres señales del mismo bot salen en UNA sola entrada.                      
  6. Un bot Elite sale antes que uno Critical.                                  
                                                                                
  ESTILO                                                                        
  - Comentarios en español. Funciones cortas, que se puedan cambiar en vivo.    
  - Python: C:\Python314\python.exe                                             
                                                                                
  AL TERMINAR, REPÓRTAME                                                        
  - Archivos creados.                                                           
  - Funciones de resumen_turno.py que reutilizaste.                             
  - Supuestos que tomaste.                                                      
  - Resultado de las pruebas (cuántas pasaron).                                 
  </pasted_content id="0bd7">                                                   
                                                                                

  Read 2 files (ctrl+o to expand)

● Me detengo antes de escribir código, porque ia/formato_anexos.md no define un
  dato que la señal 1 necesita. Como me pediste no inventar formatos, te
  pregunto.

  Formato de las líneas WARN de [host-monitor]. El documento describe la
  estructura general de la línea (AAAA-MM-DD HH:MM:SS UTC NIVEL [componente] 
  mensaje), pero no dice cómo viene el uso de memoria dentro del mensaje.
  Necesito saber:

  1. ¿Cómo aparece el porcentaje? Por ejemplo mem=91%, memoria=91.5%, memory 
  usage 91% u otro formato. ¿Puede traer decimales?
  2. ¿Las líneas de memoria comparten el componente con otras métricas, como CPU
   o disco? Es decir, ¿debo filtrar por la palabra "mem" en el mensaje?

  Con una o dos líneas de ejemplo inventadas, con el mismo formato pero sin
  datos reales, me basta. Mientras tanto no creé ningún archivo.

  Todo lo demás está claro y lo tomo así:
  - resumen_turno._parsear_log, _leer_csv, colas_problema (la regla es > 100, la
   misma que pides) y OFFSET_CO.
  - Para colas_problema solo reutilizo el cálculo de dead-letter y de colas sin
  consumidores. El agrupamiento por bot y la prioridad los escribo en el archivo
   nuevo.
  - bots_duracion_sube devuelve datos sin nivel_servicio, así que la prioridad
  la saco leyendo el CSV con _leer_csv.
  - Para la señal 5 uso las regex RE_ID, RE_NOMBRE y RE_DX solo para detectar.
  Nunca imprimo los valores.

❯                                                                               
                                                                                
  <pasted_content id="0bd7">                                                    
  Respuestas:                                                                   
                                                                                
  1. Formato del mensaje de memoria:                                            
     Uso de memoria en <servidor>: NN% (X.X GB / Y GB)                          
     En el anexo el porcentaje viene entero, pero acepta decimales por si       
  acaso.                                                                        
                                                                                
     Ejemplos inventados:                                                       
     2026-01-05 10:00:00 UTC WARN [host-monitor] Uso de memoria en              
  servidor-prueba-01: 88% (7.0 GB / 8 GB)                                       
     2026-01-05 10:07:30 UTC WARN [host-monitor] Uso de memoria en              
  servidor-prueba-01: 93% (7.4 GB / 8 GB)                                       
                                                                                
  2. En el anexo [host-monitor] solo trae memoria. Aun así, filtra por el texto 
     "Uso de memoria" para no confundir otra métrica si aparece en el futuro.   
                                                                                
  3. Te autorizo UNA excepción a la regla de no tocar .md: agrega esta sección  
     al final de ia/formato_anexos.md, con el formato y los ejemplos inventados 
     de arriba. Ningún otro .md.                                                
                                                                                
  Tu plan de reutilización está bien. Sigue.                                    
  </pasted_content id="0bd7">                                                   
                                                                                

● Update(ia\formato_anexos.md)
  ⎿  Added 14 lines
      58  q.otra.dlq                          10              0          
             0   4 horas
      59  
      60  == PARTE 2 · MUESTRA ==
      61 +                                                               
      62 +## Líneas de memoria en el Anexo A                             
      63 +                                                               
      64 +Líneas WARN del componente [host-monitor]. En el anexo solo tra
         +e memoria,                                                     
      65 +pero se filtra por el texto "Uso de memoria" por si aparece otr
         +a métrica.                                                     
      66 +                                                               
      67 +Formato del mensaje:                                           
      68 +Uso de memoria en <servidor>: NN% (X.X GB / Y GB)              
      69 +                                                               
      70 +- El porcentaje viene entero en el anexo, pero puede traer deci
         +males.                                                         
      71 +                                                               
      72 +Ejemplos (inventados):                                         
      73 +2026-01-05 10:00:00 UTC WARN [host-monitor] Uso de memoria en s
         +ervidor-prueba-01: 88% (7.0 GB / 8 GB)                         
      74 +2026-01-05 10:07:30 UTC WARN [host-monitor] Uso de memoria en s
         +ervidor-prueba-01: 93% (7.4 GB / 8 GB)                         

● Write(supervisor_alertas.py)
  ⎿  Wrote 163 lines to supervisor_alertas.py
      1 """Supervisor personal de alertas: agrupa las señales por bot.
      2 
      3 Reutiliza los lectores de resumen_turno (log, tablero, colas).
      4 Cada función recibe texto o líneas ya leídas, no rutas. Solo bibl
        ioteca estándar.
      5 """
      6 import argparse
      7 import re
      8 import sys
      9 from collections import Counter
     … +174 lines (ctrl+o to expand)

● Write(test_supervisor_alertas.py)
  ⎿  Wrote 92 lines to test_supervisor_alertas.py
       2 import unittestsupervisor de alertas, con datos inventados."""
       3 
       4 import supervisor_alertas as sa
       5 
       6 ENC = ("bot,cliente,nivel_servicio,schedule_esperado,fecha,ejecu
       7        "ejecuciones_ok,ejecuciones_error,tasa_exito,duracion_pro
         medio_min")
       8 
       9 
      10 def _csv(*filas):
     … +99 lines (ctrl+o to expand)

● Bash(/c/Python314/python.exe -m unittest test_supervisor_alertas -v 2>&1 |
      tail -20; git status --short)
  ⎿  test_dlq_sin_consumidores_y_pocos_mensajes_no_alerta (test_supervisor_
     alertas.TestSupervisor.test_dlq_sin_consumidores_y_pocos_mensajes_no_a
     lerta) ... ok
     … +13 lines (ctrl+o to expand)

● Las 7 pruebas pasaron (7 de 7). No hice commit. Tampoco ejecuté el script
  contra anexos/, solo con datos inventados.

  Archivos
  - Creados: supervisor_alertas.py y test_supervisor_alertas.py.
  - Modificado, con tu excepción: ia/formato_anexos.md. Le agregué al final la
  sección "Líneas de memoria en el Anexo A". No toqué resumen_turno.py,
  test_resumen_turno.py ni ningún otro .md.
  - El editor marca un aviso de lint (MD033) en la línea <servidor> del .md. Es
  solo el marcador de posición del formato y es inofensivo. Si prefieres, lo
  cambio por otra notación.

  Funciones de resumen_turno.py que reutilicé
  - _parsear_log
  - _leer_csv
  - colas_problema
  - bots_duracion_sube
  - OFFSET_CO
  - RE_ID, RE_NOMBRE y RE_DX, solo para detectar. Nunca imprimo los valores.

  Funciones nuevas que tuve que escribir
  - senal_memoria
  - senales_colas, que mapea cola a bot
  - senales_duracion
  - senal_sensibles
  - prioridades, que lee nivel_servicio del CSV
  - agrupar
  - formatear
  - main

  Supuestos
  - El 90% de memoria es una constante UMBRAL_MEMORIA, marcada "supuesto a
  confirmar con Dirección".
  - La relación cola a bot está en el diccionario COLA_A_BOT, marcada "supuesto:
   el nombre de la cola corresponde al bot".
  - La señal de memoria exige nivel WARN, el componente [host-monitor] y el
  texto "Uso de memoria".
  - El bot que no tiene nivel_servicio en el Anexo B sale como P? y va al final.
   Esto lo decidí yo y no estaba en tu especificación.
  - Una cola con alerta que no está en el diccionario no se asigna a ningún bot.
   Se imprime en una línea aparte al final.
  - La señal de datos sensibles agrupa por hora UTC, por ejemplo 2026-01-05 
  02:00 UTC (3). No muestra la hora exacta de cada línea.
  - La prioridad de un bot sale de cualquier fila suya en el Anexo B.
  - Un bot cuenta como "con alertas" solo si tiene alguna señal. La línea final
  de bots sin alertas sale de los bots que aparecen en el Anexo B.
  - El código de salida es 1 si algún bot con alerta es P1. Un P1 sin alertas no
   lo activa.

  Pruebas
  - Memoria: 89% no alerta; 91% sí, con la hora correcta en UTC y Colombia.
  - Una .dlq con 0 consumidores y pocos mensajes no genera alerta.
  - Un bot con ejecuciones_esperadas = 0 el fin de semana no genera alerta de
  duración.
  - La salida de datos sensibles no contiene el nombre, el documento ni el
  diagnóstico, ni completos ni parciales.
  - Tres señales del mismo bot salen en una sola entrada.
  - Un bot Elite sale antes que uno Critical, y el código de salida es 1 con un
  P1.

❯                                                                               
                                                                                
  <pasted_content id="0bd7">                                                    
  Revisé tu reporte. Un ajuste antes de seguir:                                 
                                                                                
  Agrega una sexta señal: "días con fallas". Reutiliza la función de            
  resumen_turno.py que lista los días con tasa de éxito bajo 100%               
  (sin contar días con ejecuciones_esperadas = 0). Cada día con falla           
  va como señal dentro de la entrada de su bot.                                 
                                                                                
  Motivo: hoy un bot que falla todos los días, pero cuya DLQ tiene              
  menos de 100 mensajes, saldría como "sin alertas". Eso no puede pasar.        
                                                                                
  Agrega una prueba: un bot con tasa 0% y DLQ pequeña DEBE salir con alerta.    
  Corre todas las pruebas y repórtame. Sin commit. Sin tocar anexos/.           
  </pasted_content id="0bd7">                                                   
                                                                                

● Update(supervisor_alertas.py)
  ⎿  Added 13 lines
      81              for r in rt.bots_duracion_sube(texto_csv)}
      82  
      83  
      84 +# ---------- Señal 6: días con fallas ----------               
      85 +def senales_fallas(texto_csv):                                 
      86 +    """{bot: [textos]}, uno por día con tasa_exito < 100% (espe
         +radas > 0)."""                                                 
      87 +    out = {}                                                   
      88 +    for f in rt.filas_tasa_baja(texto_csv):                    
      89 +        out.setdefault(f["bot"], []).append(                   
      90 +            f"Falla {f['fecha']}: tasa {f['tasa_exito']} "     
      91 +            f"(ok={f['ejecuciones_ok']}, error={f['ejecuciones_
         +error']})")                                                    
      92 +    for textos in out.values():                                
      93 +        textos.sort()  # ISO: orden de texto = orden de fecha  
      94 +    return out                                                 
      95 +                                                               
      96 +                                                               
      97  # ---------- Señal 5: datos sensibles ----------
      98  def senal_sensibles(lineas):
      99      """Texto con cuántas líneas y a qué horas. Nunca muestra lo
          s valores."""

● Update(supervisor_alertas.py)
  ⎿  Added 3 lines
      130              agregar(bot, t)
      131      for bot, t in senales_duracion(texto_b).items():
      132          agregar(bot, t)
      133 +    for bot, textos in senales_fallas(texto_b).items():       
      134 +        for t in textos:                                      
      135 +            agregar(bot, t)                                   
      136      agregar(BOT_LOG, senal_sensibles(lineas_a))
      137      return alertas, prioridades(texto_b), huerfanas
      138  

● Update(test_supervisor_alertas.py)
  ⎿  Added 13 lines
      77          texto, _ = sa.formatear(alertas, prio, h)
      78          self.assertEqual(texto.count("bot_radicacion_eps"), 1)
      79  
      80 +    def test_tasa_0_con_dlq_pequena_sale_con_alerta(self):     
      81 +        # q.informes.internos.dlq tiene 20 mensajes: la DLQ sol
         +a no alerta                                                    
      82 +        csv_b = _csv(                                          
      83 +            "bot_informes_internos,Cliente X,Standard,diario 02
         +:00,2026-01-05,1,0,1,0%,20",                                   
      84 +            "bot_informes_internos,Cliente X,Standard,diario 02
         +:00,2026-01-06,1,0,1,0%,20",                                   
      85 +            "bot_informes_internos,Cliente X,Standard,diario 02
         +:00,2026-01-10,0,0,0,0%,0",                                    
      86 +        )                                                      
      87 +        alertas, prio, h = sa.agrupar([], csv_b, COLAS.splitlin
         +es())                                                          
      88 +        self.assertIn("bot_informes_internos", alertas)        
      89 +        self.assertEqual(len(alertas["bot_informes_internos"]),
         + 2)  # sábado no cuenta                                        
      90 +        texto, _ = sa.formatear(alertas, prio, h)              
      91 +        self.assertNotIn("Sin alertas: bot_informes_internos", 
         +texto)                                                         
      92 +                                                               
      93      def test_elite_antes_que_critical_y_codigo_salida(self):
      94          alertas = {"bot_c": ["x"], "bot_e": ["y"]}
      95          prio = {"bot_c": 2, "bot_e": 1, "bot_s": 3}

● Bash(/c/Python314/python.exe -m unittest test_supervisor_alertas
      test_resumen_turno 2>&1 | tail -8; git status --short)
  ⎿  ...............
     ----------------------------------------------------------------------
     Ran 15 tests in 0.013s
     … +5 lines (ctrl+o to expand)

● Agregué la sexta señal, "días con fallas", y pasaron las 15 pruebas: 8 del
  supervisor y 7 de test_resumen_turno.py. No hice commit ni toqué anexos/.

  Cambios en supervisor_alertas.py
  - Función nueva senales_fallas. Reutiliza filas_tasa_baja de resumen_turno.py,
   que ya excluye los días con ejecuciones_esperadas = 0.
  - Cada día con tasa menor a 100% es una línea dentro de la entrada de su bot,
  ordenada por fecha. Por ejemplo: Falla 2026-01-05: tasa 0% (ok=0, error=1).
  - agrupar ahora la incluye junto a las otras señales.

  Prueba nueva
  - test_tasa_0_con_dlq_pequena_sale_con_alerta: bot_informes_internos tiene
  tasa 0% dos días hábiles y su DLQ tiene 20 mensajes, así que la DLQ sola no
  alerta.
  - Ahora el bot sale con alerta, con 2 fallas. El sábado con 0 ejecuciones
  esperadas no cuenta.
  - La línea "Sin alertas" no lo incluye.

  Efecto que debes saber: un bot que falla pocos días ahora aparece con alerta
  aunque la falla sea aislada. Esto es lo que pediste. Si en los datos reales
  muchos bots tienen días con tasa menor a 100%, la salida va a ser más larga.
❯ <ide_opened_file>The user opened the file                                     
  c:\PROYECTOS\DSI_Factory\test_supervisor_alertas.py in the IDE. This may or   
  may not be related to the current task.</ide_opened_file>                     

❯ Ajuste de orden: dentro de la misma prioridad, ordena primero el bot          
  con más señales; si empatan, por nombre. Agrega una prueba: dos bots P1,      
  el de más señales sale primero. Corre todas las pruebas. Sin commit.          

● Update(supervisor_alertas.py)
  ⎿  Added 3 lines, removed 3 lines
      137      return alertas, prioridades(texto_b), huerfanas
      138  
      139  
      140 -def _clave(bot, prio):                                        
      141 -    """Orden P1..P4; bots sin nivel conocido al final."""     
      142 -    return (prio.get(bot) or 9, bot)                          
      140 +def _clave(bot, prio, alertas):                               
      141 +    """Orden P1..P4 (sin nivel al final); luego más señales pr
          +imero; luego nombre."""                                       
      142 +    return (prio.get(bot) or 9, -len(alertas.get(bot, [])), bo
          +t)                                                            
      143  
      144  
      145  def formatear(alertas, prio, huerfanas=()):

● Update(supervisor_alertas.py)
  ⎿  Added 1 line, removed 1 line
      146      """Texto de salida y código de salida (1 si hay algún P1).
           """
      147      out = []
      148      hay_p1 = False
      149 -    for bot in sorted(alertas, key=lambda b: _clave(b, prio)):
      149 +    for bot in sorted(alertas, key=lambda b: _clave(b, prio, a
          +lertas)):                                                     
      150          p = prio.get(bot)
      151          hay_p1 = hay_p1 or p == 1
      152          out.append(f"[{'P' + str(p) if p else 'P?'}] {bot}")

● Update(supervisor_alertas.py)
  ⎿  Added 1 line, removed 1 line
      151          hay_p1 = hay_p1 or p == 1
      152          out.append(f"[{'P' + str(p) if p else 'P?'}] {bot}")
      153          out.extend(f"    - {t}" for t in alertas[bot])
      154 -    sanos = sorted((b for b in prio if b not in alertas), key=
          -lambda b: _clave(b, prio))                                    
      154 +    sanos = sorted((b for b in prio if b not in alertas), key=
          +lambda b: _clave(b, prio, alertas))                           
      155      out.append("Sin alertas: " + (", ".join(sanos) if sanos el
           se "(ninguno)"))
      156      if huerfanas:
      157          out.append("Colas con alerta sin bot asignado: " + ", 
           ".join(huerfanas))

● Update(test_supervisor_alertas.py)
  ⎿  Added 7 lines
       90          texto, _ = sa.formatear(alertas, prio, h)
       91          self.assertNotIn("Sin alertas: bot_informes_internos",
            texto)
       92  
       93 +    def test_mismo_p1_mas_senales_primero_y_empate_por_nombre(
          +self):                                                        
       94 +        alertas = {"bot_a": ["x"], "bot_z": ["x", "y", "z"], "
          +bot_b": ["x"]}                                                
       95 +        prio = {"bot_a": 1, "bot_z": 1, "bot_b": 1}           
       96 +        texto, _ = sa.formatear(alertas, prio)                
       97 +        self.assertLess(texto.index("bot_z"), texto.index("bot
          +_a"))  # más señales                                          
       98 +        self.assertLess(texto.index("bot_a"), texto.index("bot
          +_b"))  # empate: nombre                                       
       99 +                                                              
      100      def test_elite_antes_que_critical_y_codigo_salida(self):
      101          alertas = {"bot_c": ["x"], "bot_e": ["y"]}
      102          prio = {"bot_c": 2, "bot_e": 1, "bot_s": 3}

● Bash(/c/Python314/python.exe -m unittest test_supervisor_alertas
      test_resumen_turno 2>&1 | tail -6)
  ⎿  ................
     ----------------------------------------------------------------------
     Ran 16 tests in 0.015s
     … +2 lines (ctrl+o to expand)

● Cambié el orden y pasaron las 16 pruebas: 9 del supervisor y 7 de
  test_resumen_turno.py. No hice commit.

  Cambio. En supervisor_alertas.py, _clave ahora ordena por prioridad, luego por
   más señales primero y luego por nombre. Cuento como señal cada línea de la
  entrada, así que cada día con falla suma una. Los bots sin alertas, que van en
   la línea final, usan la misma regla con 0 señales, es decir, por prioridad y
  nombre.

  Prueba nueva. test_mismo_p1_mas_senales_primero_y_empate_por_nombre usa tres
  bots P1:
  - bot_z, con 3 señales, sale primero.
  - Los empatados bot_a y bot_b, con 1 señal cada uno, salen en orden de nombre.

  Efecto. Un bot con muchos días de falla sube dentro de su prioridad, porque
  cada día cuenta como una señal. Si prefieres contar las fallas como una sola
  señal, lo ajusto.

❯                                                                               
                                                                                
  <pasted_content id="0bd7">                                                    
  Sí, ajústalo: ordena por cantidad de TIPOS de señal distintos, no por         
  líneas. Todos los días con falla cuentan como un solo tipo. Actualiza la      
  prueba para que lo verifique: un bot con 5 días de falla (1 tipo) sale        
  después de uno con 2 tipos. Corre todas las pruebas. Sin commit.              
  </pasted_content id="0bd7">                                                   
                                                                                

  Searched for 1 pattern (ctrl+o to expand)

● Bash(sed -n 58,76p supervisor_alertas.py && sed -n 116,160p
      supervisor_alertas.py)
  ⎿  # ---------- Señales 2 y 3: colas ----------
     def senales_colas(lineas):
         """Devuelve {bot: [textos]} y la lista de colas sin bot asignado."
     … +31 lines (ctrl+o to expand)

● Bash(/c/Python314/python.exe - <<'EOF'
      p='supervisor_alertas.py'…)
  ⎿  .................
     ----------------------------------------------------------------------
     Ran 17 tests in 0.015s
     … +6 lines (ctrl+o to expand)

● El orden ahora cuenta tipos de señal distintos, y pasaron las 17 pruebas: 10
  del supervisor y 7 de test_resumen_turno.py. No hice commit.

  Cambios en supervisor_alertas.py
  - Cada señal ahora se guarda con su tipo: (tipo, texto). Los tipos son
  memoria, cola_sin_consumidores, dead_letter, duracion, fallas y
  datos_sensibles.
  - Todos los días con falla llevan el tipo fallas, así que cuentan como un solo
   tipo.
  - _clave ordena por prioridad, luego por más tipos distintos y luego por
  nombre.
  - La salida impresa no cambió. Siguen apareciendo todas las líneas, incluida
  cada falla por día.

  Pruebas
  - Nueva test_cinco_dias_de_falla_son_un_tipo_y_van_despues_de_dos_tipos: un
  bot con 5 días de falla (1 tipo) sale después de uno con 2 tipos.
  - Ajusté la prueba de empate para usar tres tipos contra uno.
  - Actualicé las otras dos pruebas que armaban alertas a mano, porque el
  formato interno cambió.

  Archivo nuevo sin explicar. En git status aparece SALIDA_SUPERVISOR.txt sin
  seguimiento. Yo no lo creé. Si lo generaste tú, no pasa nada; solo ten cuidado
   de no incluirlo en un commit sin revisarlo, porque no sé qué contiene.