"""Resumen de turno: procesa los anexos A (log), B (CSV) y C (colas).

Cada función recibe texto o líneas ya leídas, no rutas, para poder
probarse con datos inventados. Solo biblioteca estándar.
"""
import argparse
import csv
import io
import re
from datetime import datetime, timedelta

NIVELES = ["DEBUG", "INFO", "WARN", "ERROR", "FATAL"]
OFFSET_CO = timedelta(hours=-5)  # Colombia = UTC-5 fijo

# AAAA-MM-DD HH:MM:SS UTC NIVEL resto
RE_LOG = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) UTC\s+(\w+)\s*(.*)$")
RE_ID = re.compile(r"\bpaciente_id=(\S+)")
RE_NOMBRE = re.compile(r'\bnombre="([^"]*)"')
RE_DX = re.compile(r"\bdx=(\S+)")


def _parsear_log(lineas):
    """Devuelve lista de (datetime_utc, nivel, resto) de las líneas válidas."""
    out = []
    for lin in lineas:
        m = RE_LOG.match(lin.strip())
        if m:
            fecha = datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S")
            out.append((fecha, m.group(2), m.group(3)))
    return out


# ---------- Tarea 1 ----------
def contar_niveles(lineas):
    """Cuenta líneas por nivel y halla el ERROR de hora más temprana."""
    registros = _parsear_log(lineas)
    conteo = {n: 0 for n in NIVELES}
    for _, nivel, _ in registros:
        if nivel in conteo:
            conteo[nivel] += 1
    errores = [r for r in registros if r[1] == "ERROR"]
    primero = None
    if errores:
        # min por hora, no el primero que aparezca en el archivo
        f, _, resto = min(errores, key=lambda r: r[0])
        primero = {
            "utc": f,
            "colombia": f + OFFSET_CO,
            "mensaje": resto,
        }
    return conteo, primero


# ---------- Tarea 2 ----------
def enmascarar_id(valor):
    """Documento: solo los 2 últimos dígitos."""
    return "*" * 6 + valor[-2:] if len(valor) >= 2 else "*" * 6


def enmascarar_nombre(valor):
    """Nombre: solo iniciales."""
    return ".".join(p[0] for p in valor.split() if p) + "."


def enmascarar_dx(valor):
    """Diagnóstico: solo la primera letra."""
    return valor[:1]


def lineas_paciente_enmascaradas(lineas):
    """Líneas con paciente_id, nombre o dx, solo con valores enmascarados.

    No se devuelve el resto de la línea para no filtrar datos sin enmascarar.
    """
    salida = []
    for fecha, _, resto in _parsear_log(lineas):
        partes = []
        m = RE_ID.search(resto)
        if m:
            partes.append("paciente_id=" + enmascarar_id(m.group(1)))
        m = RE_NOMBRE.search(resto)
        if m:
            partes.append("nombre=" + enmascarar_nombre(m.group(1)))
        m = RE_DX.search(resto)
        if m:
            partes.append("dx=" + enmascarar_dx(m.group(1)))
        if partes:
            salida.append(f"{fecha:%Y-%m-%d %H:%M:%S} UTC " + " ".join(partes))
    return salida


# ---------- Anexo B ----------
def _leer_csv(texto):
    # Quita comentarios (#) y líneas vacías antes del encabezado CSV
    limpias = [l for l in texto.splitlines()
               if l.strip() and not l.lstrip().startswith("#")]
    return list(csv.DictReader(io.StringIO("\n".join(limpias))))


def _esperadas(fila):
    return int(fila["ejecuciones_esperadas"])


# ---------- Tarea 3 ----------
def bots_duracion_sube(texto_csv, umbral=0.5):
    """Bots cuya duración del último día supera en >50% el promedio de sus
    3 primeros días. Se ignoran los días con ejecuciones_esperadas = 0
    (tanto en el promedio como al elegir el último día).
    Resultado ordenado por fecha del último día.
    """
    por_bot = {}
    for f in _leer_csv(texto_csv):
        if _esperadas(f) > 0:
            por_bot.setdefault(f["bot"], []).append(f)
    marcados = []
    for bot, filas in por_bot.items():
        filas.sort(key=lambda f: f["fecha"])  # ISO: orden de texto = orden de fecha
        if len(filas) < 4:  # hace falta línea base (3) + un último día
            continue
        base = [float(f["duracion_promedio_min"]) for f in filas[:3]]
        prom = sum(base) / 3
        ultimo = filas[-1]
        dur = float(ultimo["duracion_promedio_min"])
        if prom > 0 and dur > prom * (1 + umbral):
            marcados.append({
                "bot": bot,
                "fecha": ultimo["fecha"],
                "promedio_base": prom,
                "ultimo": dur,
                "subida_pct": (dur / prom - 1) * 100,
            })
    marcados.sort(key=lambda r: (r["fecha"], r["bot"]))
    return marcados


# ---------- Tarea 4 ----------
def filas_tasa_baja(texto_csv):
    """Filas con tasa_exito < 100%, sin las de ejecuciones_esperadas = 0."""
    out = []
    for f in _leer_csv(texto_csv):
        if _esperadas(f) == 0:
            continue
        tasa = float(f["tasa_exito"].strip().rstrip("%"))  # quita el %
        if tasa < 100:
            out.append(f)
    return out


# ---------- Tarea 5 ----------
def colas_problema(lineas):
    """Solo PARTE 1 del anexo C.

    Devuelve (sin_consumidores, dlq_llenas):
    - colas de trabajo con mensajes_listos > 0 y consumidores = 0
    - colas .dlq con mensajes_listos > 100
    """
    en_parte1 = False
    sin_consumidores, dlq_llenas = [], []
    for lin in lineas:
        s = lin.strip()
        if s.startswith("== PARTE"):
            en_parte1 = s.startswith("== PARTE 1")
            continue
        if not en_parte1 or not s or s.startswith("#") or s.startswith("cola "):
            continue
        t = s.split()
        if len(t) < 4 or not (t[1].isdigit() and t[3].isdigit()):
            continue  # la edad trae espacios; solo usamos las 4 primeras columnas
        nombre, listos, consumidores = t[0], int(t[1]), int(t[3])
        if nombre.endswith(".dlq"):
            if listos > 100:
                dlq_llenas.append((nombre, listos))
        elif listos > 0 and consumidores == 0:
            sin_consumidores.append((nombre, listos))
    return sin_consumidores, dlq_llenas


# ---------- main ----------
def main(argv=None):
    ap = argparse.ArgumentParser(description="Resumen de turno")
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

    print("== 1. Líneas por nivel ==")
    conteo, err = contar_niveles(lineas_a)
    for n in NIVELES:
        print(f"{n}: {conteo[n]}")
    if err:
        print(f"ERROR más temprano: {err['utc']:%Y-%m-%d %H:%M:%S} UTC / "
              f"{err['colombia']:%Y-%m-%d %H:%M:%S} Colombia - {err['mensaje']}")
    else:
        print("No hay líneas ERROR")

    print("\n== 2. Datos de paciente (enmascarados) ==")
    for lin in lineas_paciente_enmascaradas(lineas_a):
        print(lin)

    print("\n== 3. Bots con duración +50% vs. primeros 3 días ==")
    for r in bots_duracion_sube(texto_b):
        print(f"{r['fecha']} {r['bot']}: base {r['promedio_base']:.1f} min -> "
              f"{r['ultimo']:.1f} min (+{r['subida_pct']:.0f}%)")

    print("\n== 4. Filas con tasa_exito < 100% ==")
    for f in filas_tasa_baja(texto_b):
        print(f"{f['fecha']} {f['bot']}: {f['tasa_exito']} "
              f"(ok={f['ejecuciones_ok']}, error={f['ejecuciones_error']})")

    print("\n== 5. Colas (PARTE 1) ==")
    sin_cons, dlq = colas_problema(lineas_c)
    for n, l in sin_cons:
        print(f"Sin consumidores: {n} ({l} listos)")
    for n, l in dlq:
        print(f"DLQ con más de 100: {n} ({l} listos)")


if __name__ == "__main__":
    main()
