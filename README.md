# DSI Factory · Reto técnico

- Python 3, solo biblioteca estándar (probado con 3.14).
- Los anexos no van en el repo: se esperan en anexos/anexo_A.txt, anexo_B.txt y anexo_C.txt (rutas con --anexo-a, --anexo-b, --anexo-c).
- Parte 4: `python resumen_turno.py`
- Parte 5: `python supervisor_alertas.py` (termina con código 1 si hay un P1)
- Pruebas de las dos partes: `python -m unittest`
- En PowerShell, para guardar la salida con tildes:
  `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; $env:PYTHONUTF8=1`
  `python resumen_turno.py | Out-File -Encoding utf8 SALIDA.txt`
