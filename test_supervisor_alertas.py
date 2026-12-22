"""Pruebas del supervisor de alertas, con datos inventados."""
import unittest

import supervisor_alertas as sa

ENC = ("bot,cliente,nivel_servicio,schedule_esperado,fecha,ejecuciones_esperadas,"
       "ejecuciones_ok,ejecuciones_error,tasa_exito,duracion_promedio_min")


def _csv(*filas):
    return "# comentario\n\n" + ENC + "\n" + "\n".join(filas) + "\n"


def _fila(bot, nivel, fecha, esp, dur):
    return f"{bot},Cliente X,{nivel},diario 02:00,{fecha},{esp},{esp},0,100%,{dur}"


def _mem(pct, hora="10:07:30"):
    return (f"2026-01-05 {hora} UTC WARN  [host-monitor] "
            f"Uso de memoria en servidor-prueba-01: {pct}% (7.4 GB / 8 GB)")


COLAS = """== PARTE 1 · ESTADO DE COLAS ==

cola                    mensajes_listos  sin_confirmar  consumidores  edad_mensaje_mas_antiguo
q.radicacion.eps                     50              0             0   3 horas
q.informes.internos.dlq              20              0             0   4 horas
q.kardex                              0              0             2   -

== PARTE 2 · MUESTRA ==
"""


class TestSupervisor(unittest.TestCase):
    def test_memoria_89_no_alerta(self):
        self.assertIsNone(sa.senal_memoria([_mem(89)]))

    def test_memoria_91_hora_utc_y_colombia(self):
        txt = sa.senal_memoria([_mem(88, "10:00:00"), _mem(91, "10:07:30")])
        self.assertIn("2026-01-05 10:07:30 UTC", txt)
        self.assertIn("2026-01-05 05:07:30 Colombia", txt)
        self.assertIn("91%", txt)

    def test_dlq_sin_consumidores_y_pocos_mensajes_no_alerta(self):
        por_bot, _ = sa.senales_colas(COLAS.splitlines())
        self.assertNotIn("bot_informes_internos", por_bot)

    def test_fin_de_semana_sin_ejecuciones_no_alerta_duracion(self):
        csv_b = _csv(
            _fila("bot_a", "Elite", "2026-01-05", 1, 20),
            _fila("bot_a", "Elite", "2026-01-06", 1, 20),
            _fila("bot_a", "Elite", "2026-01-07", 1, 20),
            _fila("bot_a", "Elite", "2026-01-08", 1, 21),
            _fila("bot_a", "Elite", "2026-01-10", 0, 100),  # sábado
        )
        self.assertEqual(sa.senales_duracion(csv_b), {})

    def test_sensibles_no_muestra_valores(self):
        log = ['2026-01-05 02:09:44 UTC DEBUG [worker-1] payload=FE-1 '
               'paciente_id=12345678 nombre="PEDRO PRUEBA FALSO" dx=Z00.0 valor=1']
        txt = sa.senal_sensibles(log)
        self.assertIn("1 líneas", txt)
        for prohibido in ("12345678", "5678", "1234", "PEDRO", "PRUEBA", "FALSO",
                          "P.P.F", "Z00", "Z0", "***"):
            self.assertNotIn(prohibido, txt)

    def test_tres_senales_un_solo_bot_una_entrada(self):
        csv_b = _csv(
            _fila("bot_radicacion_eps", "Elite", "2026-01-05", 1, 20),
            _fila("bot_radicacion_eps", "Elite", "2026-01-06", 1, 20),
            _fila("bot_radicacion_eps", "Elite", "2026-01-07", 1, 20),
            _fila("bot_radicacion_eps", "Elite", "2026-01-08", 1, 40),
        )
        alertas, prio, h = sa.agrupar([_mem(95)], csv_b, COLAS.splitlines())
        self.assertEqual(list(alertas), ["bot_radicacion_eps"])
        self.assertEqual(len(alertas["bot_radicacion_eps"]), 3)
        texto, _ = sa.formatear(alertas, prio, h)
        self.assertEqual(texto.count("bot_radicacion_eps"), 1)

    def test_tasa_0_con_dlq_pequena_sale_con_alerta(self):
        # q.informes.internos.dlq tiene 20 mensajes: la DLQ sola no alerta
        csv_b = _csv(
            "bot_informes_internos,Cliente X,Standard,diario 02:00,2026-01-05,1,0,1,0%,20",
            "bot_informes_internos,Cliente X,Standard,diario 02:00,2026-01-06,1,0,1,0%,20",
            "bot_informes_internos,Cliente X,Standard,diario 02:00,2026-01-10,0,0,0,0%,0",
        )
        alertas, prio, h = sa.agrupar([], csv_b, COLAS.splitlines())
        self.assertIn("bot_informes_internos", alertas)
        self.assertEqual(len(alertas["bot_informes_internos"]), 2)  # sábado no cuenta
        texto, _ = sa.formatear(alertas, prio, h)
        self.assertNotIn("Sin alertas: bot_informes_internos", texto)

    def test_mismo_p1_mas_senales_primero_y_empate_por_nombre(self):
        alertas = {"bot_a": [("memoria", "x")],
                   "bot_z": [("memoria", "x"), ("dead_letter", "y"), ("duracion", "z")],
                   "bot_b": [("memoria", "x")]}
        prio = {"bot_a": 1, "bot_z": 1, "bot_b": 1}
        texto, _ = sa.formatear(alertas, prio)
        self.assertLess(texto.index("bot_z"), texto.index("bot_a"))  # más tipos
        self.assertLess(texto.index("bot_a"), texto.index("bot_b"))  # empate: nombre

    def test_cinco_dias_de_falla_son_un_tipo_y_van_despues_de_dos_tipos(self):
        fallas = [("fallas", f"Falla {d}") for d in range(5)]  # 5 líneas, 1 tipo
        alertas = {"bot_a": fallas,
                   "bot_b": [("memoria", "x"), ("duracion", "y")]}  # 2 tipos
        prio = {"bot_a": 1, "bot_b": 1}
        texto, _ = sa.formatear(alertas, prio)
        self.assertLess(texto.index("bot_b"), texto.index("bot_a"))

    def test_elite_antes_que_critical_y_codigo_salida(self):
        alertas = {"bot_c": [("memoria", "x")], "bot_e": [("memoria", "y")]}
        prio = {"bot_c": 2, "bot_e": 1, "bot_s": 3}
        texto, codigo = sa.formatear(alertas, prio)
        self.assertLess(texto.index("bot_e"), texto.index("bot_c"))
        self.assertIn("Sin alertas: bot_s", texto)
        self.assertEqual(codigo, 1)
        _, codigo2 = sa.formatear({"bot_c": [("memoria", "x")]}, prio)
        self.assertEqual(codigo2, 0)


if __name__ == "__main__":
    unittest.main()
