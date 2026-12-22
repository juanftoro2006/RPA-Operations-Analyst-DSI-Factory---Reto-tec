"""Supervisor personal de alertas: agrupa las señales por bot.

Reutiliza los lectores de resumen_turno (log, tablero, colas).
Cada función recibe texto o líneas ya leídas, no rutas. Solo biblioteca estándar.
"""
import argparse
import re
import sys
from collections import Counter

import resumen_turno as rt

# supuesto a confirmar con Dirección
UMBRAL_MEMORIA = 90.0

UMBRAL_DLQ = 100  # más de 100 mensajes en una .dlq

# El log del Anexo A pertenece a este bot
BOT_LOG = "bot_radicacion_eps"

# supuesto: el nombre de la cola corresponde al bot
COLA_A_BOT = {
    "q.radicacion.eps": "bot_radicacion_eps",
    "q.facturacion.electronica": "bot_facturacion_electronica",
    "q.facturacion.electronica.dlq": "bot_facturacion_electronica",
    "q.autorizaciones": "bot_autorizaciones",
    "q.kardex": "bot_kardex_medicamentos",
    "q.informes.internos.dlq": "bot_informes_internos",
}

# nivel_servicio del Anexo B -> prioridad
PRIORIDAD = {"Elite": 1, "Critical": 2, "Standard": 3, "Standby": 4}

# Uso de memoria en <servidor>: NN% (X.X GB / Y GB)
RE_MEMORIA = re.compile(r"\[host-monitor\]\s+Uso de memoria en (\S+?):\s*(\d+(?:\.\d+)?)%")


def _hora(f):
    """Fecha UTC y Colombia en una sola cadena."""
    return f"{f:%Y-%m-%d %H:%M:%S} UTC / {f + rt.OFFSET_CO:%Y-%m-%d %H:%M:%S} Colombia"


# ---------- Señal 1: memoria ----------
def senal_memoria(lineas, umbral=UMBRAL_MEMORIA):
    """Texto de alerta si algún WARN de memoria llega al umbral; si no, None."""
    pts = []
    for fecha, nivel, resto in rt._parsear_log(lineas):
        m = RE_MEMORIA.search(resto)
        if nivel == "WARN" and m:
            pts.append((fecha, float(m.group(2))))
    altos = [p for p in pts if p[1] >= umbral]
    if not altos:
        return None
    primero = min(altos, key=lambda p: p[0])
    maximo = max(altos, key=lambda p: p[1])
    return (f"Memoria >= {umbral:g}%: primera vez {_hora(primero[0])} "
            f"({primero[1]:g}%); máximo {maximo[1]:g}% a las {_hora(maximo[0])}")


# ---------- Señales 2 y 3: colas ----------
def senales_colas(lineas):
    """Devuelve {bot: [(tipo, texto)]} y la lista de colas sin bot asignado."""
    sin_cons, dlq = rt.colas_problema(lineas)
    por_bot, huerfanas = {}, []
    for lista, tipo, plantilla in (
            (sin_cons, "cola_sin_consumidores", "Cola {} sin consumidores ({} mensajes listos)"),
            (dlq, "dead_letter", "Dead-letter {} con {} mensajes")):
        for nombre, n in lista:
            bot = COLA_A_BOT.get(nombre)
            if bot is None:
                huerfanas.append(nombre)
            else:
                por_bot.setdefault(bot, []).append((tipo, plantilla.format(nombre, n)))
    return por_bot, huerfanas


# ---------- Señal 4: duración ----------
def senales_duracion(texto_csv):
    """{bot: texto} de los bots cuya duración sube más de 50%."""
    return {r["bot"]: (f"Duración {r['fecha']}: {r['ultimo']:.1f} min vs base "
                       f"{r['promedio_base']:.1f} min (+{r['subida_pct']:.0f}%)")
            for r in rt.bots_duracion_sube(texto_csv)}


# ---------- Señal 6: días con fallas ----------
def senales_fallas(texto_csv):
    """{bot: [textos]}, uno por día con tasa_exito < 100% (esperadas > 0)."""
    out = {}
    for f in rt.filas_tasa_baja(texto_csv):
        out.setdefault(f["bot"], []).append(
            f"Falla {f['fecha']}: tasa {f['tasa_exito']} "
            f"(ok={f['ejecuciones_ok']}, error={f['ejecuciones_error']})")
    for textos in out.values():
        textos.sort()  # ISO: orden de texto = orden de fecha
    return out


# ---------- Señal 5: datos sensibles ----------
def senal_sensibles(lineas):
    """Texto con cuántas líneas y a qué horas. Nunca muestra los valores."""
    horas = Counter()
    for fecha, _, resto in rt._parsear_log(lineas):
        if rt.RE_ID.search(resto) or rt.RE_NOMBRE.search(resto) or rt.RE_DX.search(resto):
            horas[f"{fecha:%Y-%m-%d %H}:00"] += 1
    if not horas:
        return None
    detalle = ", ".join(f"{h} UTC ({n})" for h, n in sorted(horas.items()))
    return f"Datos sensibles en el log: {sum(horas.values())} líneas. Horas: {detalle}"


# ---------- Prioridad ----------
def prioridades(texto_csv):
    """{bot: n} con n=1..4 según nivel_servicio del Anexo B."""
    return {f["bot"]: PRIORIDAD.get(f["nivel_servicio"].strip())
            for f in rt._leer_csv(texto_csv)}


# ---------- Agrupar por bot ----------
def agrupar(lineas_a, texto_b, lineas_c):
    """Devuelve (alertas, prio, huerfanas): alertas = {bot: [(tipo, texto)]}."""
    alertas = {}

    def agregar(bot, tipo, texto):
        if texto:
            alertas.setdefault(bot, []).append((tipo, texto))

    agregar(BOT_LOG, "memoria", senal_memoria(lineas_a))
    colas, huerfanas = senales_colas(lineas_c)
    for bot, items in colas.items():
        for tipo, t in items:
            agregar(bot, tipo, t)
    for bot, t in senales_duracion(texto_b).items():
        agregar(bot, "duracion", t)
    for bot, textos in senales_fallas(texto_b).items():
        for t in textos:  # todos los días con falla son un solo tipo
            agregar(bot, "fallas", t)
    agregar(BOT_LOG, "datos_sensibles", senal_sensibles(lineas_a))
    return alertas, prioridades(texto_b), huerfanas


def _clave(bot, prio, alertas):
    """Orden P1..P4 (sin nivel al final); luego más TIPOS de señal; luego nombre."""
    tipos = {tipo for tipo, _ in alertas.get(bot, [])}
    return (prio.get(bot) or 9, -len(tipos), bot)


def formatear(alertas, prio, huerfanas=()):
    """Texto de salida y código de salida (1 si hay algún P1)."""
    out = []
    hay_p1 = False
    for bot in sorted(alertas, key=lambda b: _clave(b, prio, alertas)):
        p = prio.get(bot)
        hay_p1 = hay_p1 or p == 1
        out.append(f"[{'P' + str(p) if p else 'P?'}] {bot}")
        out.extend(f"    - {t}" for _, t in alertas[bot])
    sanos = sorted((b for b in prio if b not in alertas), key=lambda b: _clave(b, prio, alertas))
    out.append("Sin alertas: " + (", ".join(sanos) if sanos else "(ninguno)"))
    if huerfanas:
        out.append("Colas con alerta sin bot asignado: " + ", ".join(huerfanas))
    return "\n".join(out), (1 if hay_p1 else 0)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Supervisor de alertas")
    ap.add_argument("--anexo-a", default="anexos/anexo_A.txt")
    ap.add_argument("--anexo-b", default="anexos/anexo_B.txt")
    ap.add_argument("--anexo-c", default="anexos/anexo_C.txt")
    a = ap.parse_args(argv)
    with open(a.anexo_a, encoding="utf-8") as fh:
        lineas_a = fh.read().splitlines()
    with open(a.anexo_b, encoding="utf-8", newline="") as fh:
        texto_b = fh.read()
    with open(a.anexo_c, encoding="utf-8") as fh:
        lineas_c = fh.read().splitlines()
    texto, codigo = formatear(*agrupar(lineas_a, texto_b, lineas_c))
    print(texto)
    return codigo


if __name__ == "__main__":
    sys.exit(main())
