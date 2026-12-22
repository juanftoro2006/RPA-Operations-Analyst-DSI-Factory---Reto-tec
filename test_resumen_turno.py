"""Pruebas con datos inventados."""
import unittest

import resumen_turno as rt

LOG = [
    '2026-10-17 01:50:02 UTC INFO  [scheduler] Disparando bot run_id=1',
    '2026-10-17 03:10:00 UTC ERROR [kernel] tardio',
    '2026-10-17 02:09:44 UTC DEBUG [worker-1] payload=FE-1 paciente_id=12345678 nombre="PEDRO PRUEBA FALSO" dx=Z00.0 valor=1',
    '2026-10-17 02:31:14 UTC ERROR [kernel] temprano',
    '2026-10-17 02:40:00 UTC WARN  [x] aviso',
]

CSV_B = """bot,cliente,nivel_servicio,schedule_esperado,fecha,ejecuciones_esperadas,ejecuciones_ok,ejecuciones_error,tasa_exito,duracion_promedio_min
bot_a,X,Elite,diario,2026-10-13,1,1,0,100%,20
bot_a,X,Elite,diario,2026-10-14,1,0,1,0%,20
bot_a,X,Elite,diario,2026-10-15,0,0,0,0%,0
bot_a,X,Elite,diario,2026-10-16,1,1,0,100%,20
bot_a,X,Elite,diario,2026-10-17,1,1,0,100%,35
bot_b,X,Elite,diario,2026-10-13,1,1,0,100%,10
bot_b,X,Elite,diario,2026-10-14,1,1,0,100%,10
bot_b,X,Elite,diario,2026-10-15,1,1,0,100%,10
bot_b,X,Elite,diario,2026-10-17,1,1,0,100%,14
"""


class TestResumen(unittest.TestCase):
    def test_enmascarado_no_filtra_valores(self):
        salida = "\n".join(rt.lineas_paciente_enmascaradas(LOG))
        self.assertNotIn("12345678", salida)
        self.assertNotIn("PEDRO", salida)
        self.assertNotIn("PRUEBA", salida)
        self.assertNotIn("FALSO", salida)
        self.assertNotIn("Z00.0", salida)
        self.assertIn("78", salida)       # 2 últimos dígitos
        self.assertIn("P.P.F.", salida)   # iniciales
        self.assertIn("dx=Z", salida)     # primera letra

    def test_tasa_baja_salta_esperadas_cero(self):
        filas = rt.filas_tasa_baja(CSV_B)
        self.assertEqual(len(filas), 1)
        self.assertEqual(filas[0]["fecha"], "2026-10-14")
        self.assertNotIn("2026-10-15", [f["fecha"] for f in filas])

    def test_duracion_marca_solo_el_que_sube_mas_de_50(self):
        # bot_a: base 20 -> 35 (+75%); bot_b: base 10 -> 14 (+40%)
        res = rt.bots_duracion_sube(CSV_B)
        self.assertEqual([r["bot"] for r in res], ["bot_a"])

    def test_error_mas_temprano(self):
        conteo, err = rt.contar_niveles(LOG)
        self.assertEqual(conteo["ERROR"], 2)
        self.assertEqual(err["mensaje"], "[kernel] temprano")
        self.assertEqual(err["utc"].hour, 2)
        self.assertEqual(err["colombia"].hour, 21)  # UTC-5, día anterior
        self.assertEqual(err["colombia"].day, 16)

    def test_csv_con_bloque_de_comentarios(self):
        cabecera = "# generado por el tablero\n# periodo: inventado\n\n"
        texto = cabecera + CSV_B
        self.assertEqual(len(rt.filas_tasa_baja(texto)), 1)
        self.assertEqual([r["bot"] for r in rt.bots_duracion_sube(texto)], ["bot_a"])

    def test_log_con_bloque_de_comentarios(self):
        lineas = ["# cabecera inventada", "# otra", ""] + LOG
        conteo, err = rt.contar_niveles(lineas)
        self.assertEqual(conteo["ERROR"], 2)
        self.assertEqual(err["mensaje"], "[kernel] temprano")
        self.assertEqual(len(rt.lineas_paciente_enmascaradas(lineas)), 1)

    def test_colas(self):
        c = [
            "== PARTE 1 · ESTADO ==",
            "cola  mensajes_listos  sin_confirmar  consumidores  edad_mensaje_mas_antiguo",
            "q.a        50  0  0   3 horas",
            "q.b         5  1  2   2 minutos",
            "q.c.dlq   150  0  0   1 dia 2 horas",
            "q.d.dlq    10  0  0   4 horas",
            "== PARTE 2 · MUESTRA ==",
            "q.zzz      99  0  0   1 hora",
        ]
        sin, dlq = rt.colas_problema(c)
        self.assertEqual(sin, [("q.a", 50)])
        self.assertEqual(dlq, [("q.c.dlq", 150)])


if __name__ == "__main__":
    unittest.main()
