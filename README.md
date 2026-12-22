# Parte 4 · resumen_turno.py

Python 3, solo biblioteca estándar (probado con 3.14).
Espera los anexos en anexos/anexo_A.txt, anexo_B.txt y anexo_C.txt (rutas con --anexo-a, --anexo-b, --anexo-c).

Correr: python resumen_turno.py
Pruebas: python -m unittest test_resumen_turno.py

En PowerShell, para guardar SALIDA.txt con tildes:
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; $env:PYTHONUTF8=1
python resumen_turno.py | Out-File -Encoding utf8 SALIDA.txt
