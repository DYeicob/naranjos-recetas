# naranjos-mar · motor (Open-Meteo: viento, oleaje y mareas). Se llama desde la orden naranjos-mar.
import json, os, sys, time, math, datetime, shutil, urllib.request, urllib.parse

UREG = {"kn": (1.0, "kn"), "kmh": (1.852, "km/h"), "ms": (0.514444, "m/s"), "mph": (1.15078, "mph")}
APIKN = {"kn": "kn", "kmh": "kmh", "ms": "ms", "mph": "mph"}

def cacheruta(lat, lon):
    d = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "naranjos")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "mar-%.3f_%.3f.json" % (float(lat), float(lon)))

def pide(url, params):
    u = url + "?" + urllib.parse.urlencode(params)
    rq = urllib.request.Request(u, headers={"User-Agent": "NaranjOS-mar/1.0 (+https://github.com/DYeicob/naranjos-recetas)"})
    with urllib.request.urlopen(rq, timeout=20) as r:
        return json.loads(r.read().decode())

def datos(lat, lon, ttl=1800):
    """Devuelve {'v': previsión de viento, 'm': marina o None} (con caché de 30 minutos)."""
    prueba = os.environ.get("NARANJOS_MAR_PRUEBA")
    if prueba:   # solo para las pruebas: ficheros en vez de internet
        v = json.load(open(os.path.join(prueba, "viento.json")))
        m = json.load(open(os.path.join(prueba, "mar.json"))) if os.path.exists(os.path.join(prueba, "mar.json")) else None
        return {"v": v, "m": m}
    f = cacheruta(lat, lon)
    try:
        if time.time() - os.path.getmtime(f) < ttl:
            return json.load(open(f))
    except Exception:
        pass
    try:
        v = pide("https://api.open-meteo.com/v1/forecast", {
            "latitude": lat, "longitude": lon, "timezone": "auto", "forecast_days": 4, "wind_speed_unit": "kn",
            "hourly": "wind_speed_10m,wind_gusts_10m,wind_direction_10m,temperature_2m,precipitation_probability"})
    except Exception:
        try: return json.load(open(f))   # sin conexión: lo último que había
        except Exception: raise
    try:
        m = pide("https://marine-api.open-meteo.com/v1/marine", {
            "latitude": lat, "longitude": lon, "timezone": "auto", "forecast_days": 4, "cell_selection": "sea",
            "hourly": "wave_height,wave_period,wave_direction,swell_wave_height,swell_wave_period,swell_wave_direction,sea_level_height_msl,sea_surface_temperature"})
    except Exception:
        m = None   # un punto sin mar (un lago, un río…): solo el viento
    d = {"v": v, "m": m}
    tmp = f + ".nuevo"
    json.dump(d, open(tmp, "w")); os.replace(tmp, f)
    return d

def serie(bloque, nombre):
    if not bloque: return None
    s = bloque.get("hourly", {}).get(nombre)
    return s

def a_int(x):
    try:
        return None if x is None or (isinstance(x, float) and math.isnan(x)) else x
    except Exception:
        return None

def indice_ahora(tiempos, zona_offset):
    ahora = datetime.datetime.fromtimestamp(time.time() + zona_offset, datetime.timezone.utc).strftime("%Y-%m-%dT%H:00")
    prueba = os.environ.get("NARANJOS_MAR_AHORA")
    if prueba: ahora = prueba
    for i, t in enumerate(tiempos):
        if t >= ahora: return i
    return max(len(tiempos) - 1, 0)

def cardinal(g):
    return ["N", "NE", "E", "SE", "S", "SW", "W", "NW"][int(((g % 360) + 22.5) // 45) % 8]

def flecha(g):   # hacia dónde va (el viento «viene de» g)
    return "↑↗→↘↓↙←↖"[int((((g + 180) % 360) + 22.5) // 45) % 8]

def mareas(t, h):
    """Pleamares y bajamares: extremos locales de la serie de altura del mar."""
    ev = []
    for i in range(1, len(h) - 1):
        a, b, c = h[i - 1], h[i], h[i + 1]
        if None in (a, b, c): continue
        if b > a and b >= c: ev.append((t[i], b, "▲"))
        elif b < a and b <= c: ev.append((t[i], b, "▼"))
    return ev

# ---- colores a la manera de las tablas de viento (fondo 256 colores) ----
def fondo_viento(kn):
    if kn is None: return 0
    for lim, c in ((5, 255), (9, 159), (13, 121), (17, 154), (21, 226), (26, 214), (31, 208), (36, 196)):
        if kn < lim: return c
    return 201
def fondo_ola(m):
    if m is None: return 0
    for lim, c in ((0.5, 195), (1.0, 153), (1.5, 117), (2.0, 75), (3.0, 69)):
        if m < lim: return c
    return 99
def celda(txt, bg, ancho=5):
    s = str(txt).center(ancho)
    return ("\x1b[48;5;%dm\x1b[38;5;16m%s\x1b[0m" % (bg, s)) if bg else s

def L(es, en, lang): return en if lang == "en" else es

def fmt(x, dec=0, ud=1.0):
    if x is None: return "–"
    v = x * ud
    return ("%.*f" % (dec, v)).replace(".", ",") if dec else str(int(round(v)))

def previsiones(d, uni):
    v, m = d["v"], d.get("m")
    off = v.get("utc_offset_seconds", 0)
    t = v["hourly"]["time"]
    ud = UREG[uni][0]
    return v, m, off, t, ud

def tabla(d, nombre, uni, lang, paso, cols_term):
    v, m, off, t, ud = previsiones(d, uni)
    n0 = indice_ahora(t, off)
    lab = 12
    ncol = max(4, (cols_term - lab - 1) // 5)
    idx = list(range(n0, min(len(t), n0 + ncol * paso), paso))
    g = lambda s, i: (s[i] if s and i < len(s) else None)
    vv, gg, dd = serie(v, "wind_speed_10m"), serie(v, "wind_gusts_10m"), serie(v, "wind_direction_10m")
    tt = serie(v, "temperature_2m")
    ole = {k: serie(m, k) for k in ("wave_height", "wave_period", "wave_direction", "swell_wave_height", "swell_wave_period", "sea_level_height_msl", "sea_surface_temperature")}
    tm = m["hourly"]["time"] if m else []
    mapa = {x: j for j, x in enumerate(tm)}
    gm = lambda k, i: (ole[k][mapa[t[i]]] if ole.get(k) and t[i] in mapa and mapa[t[i]] < len(ole[k]) else None)
    out = []
    O, Z, D = "\x1b[1;38;5;208m", "\x1b[0m", "\x1b[2m"
    out.append("%s%s%s  %s(%s)%s" % (O, nombre, Z, D, UREG[uni][1], Z))
    # fila de días
    dias, cur, n = [], None, 0
    for i in idx:
        dia = t[i][:10]
        if dia != cur:
            if cur is not None: dias.append((cur, n))
            cur, n = dia, 0
        n += 1
    dias.append((cur, n))
    fila = " " * lab
    for dia, n in dias:
        dt = datetime.date.fromisoformat(dia)
        nombre_dia = (dt.strftime("%a %d")).center(5 * n)
        fila += "\x1b[7m" + nombre_dia[:5 * n] + "\x1b[0m"
    out.append(fila)
    def row(etq, f):
        out.append(etq.ljust(lab)[:lab] + "".join(f(i) for i in idx))
    row(L("Hora", "Hour", lang), lambda i: ("%sh" % t[i][11:13]).center(5))
    row(L("Viento", "Wind", lang), lambda i: celda(fmt(g(vv, i), 0, ud), fondo_viento(g(vv, i))))
    row(L("Rachas", "Gusts", lang), lambda i: celda(fmt(g(gg, i), 0, ud), fondo_viento(g(gg, i))))
    row(L("Dirección", "Direction", lang), lambda i: ((flecha(g(dd, i)) + " " + cardinal(g(dd, i))) if g(dd, i) is not None else "–").center(5))
    if m:
        row(L("Ola (m)", "Waves (m)", lang), lambda i: celda(fmt(gm("wave_height", i), 1), fondo_ola(gm("wave_height", i))))
        row(L("Periodo (s)", "Period (s)", lang), lambda i: fmt(gm("wave_period", i), 0).center(5))
        row(L("Dir. ola", "Wave dir.", lang), lambda i: ((flecha(gm("wave_direction", i)) + " " + cardinal(gm("wave_direction", i))) if gm("wave_direction", i) is not None else "–").center(5))
        row(L("Fondo (m)", "Swell (m)", lang), lambda i: fmt(gm("swell_wave_height", i), 1).center(5))
        row(L("Fondo (s)", "Swell (s)", lang), lambda i: fmt(gm("swell_wave_period", i), 0).center(5))
        row(L("Marea (m)", "Tide (m)", lang), lambda i: fmt(gm("sea_level_height_msl", i), 1).center(5))
        row(L("Agua (°C)", "Water (°C)", lang), lambda i: fmt(gm("sea_surface_temperature", i), 0).center(5))
    row(L("Aire (°C)", "Air (°C)", lang), lambda i: fmt(g(tt, i), 0).center(5))
    if m and ole["sea_level_height_msl"]:
        ev = [e for e in mareas(tm, ole["sea_level_height_msl"]) if e[0] >= t[n0]][:5]
        if ev:
            out.append("")
            nom = {"▲": L("pleamar", "high", lang), "▼": L("bajamar", "low", lang)}
            out.append("%s%s:%s " % (O, L("Mareas", "Tides", lang), Z) + "  ".join("%s %s %s (%s m)" % (e[2], nom[e[2]], e[0][5:].replace("T", " "), fmt(e[1], 1)) for e in ev))
    out.append("")
    out.append(D + L("Datos de Open-Meteo.com (CC BY 4.0). Orientativo: las mareas y corrientes son de ~8 km y no sustituyen al almanaque náutico ni al parte oficial.",
                     "Data from Open-Meteo.com (CC BY 4.0). Indicative only: tides and currents are ~8 km and do not replace the nautical almanac or the official forecast.", lang) + Z)
    return "\n".join(out)

def barra(d, nombre, uni, lang):
    v, m, off, t, ud = previsiones(d, uni)
    i = indice_ahora(t, off)
    vv, gg, dd = serie(v, "wind_speed_10m"), serie(v, "wind_gusts_10m"), serie(v, "wind_direction_10m")
    u = UREG[uni][1]
    tm = m["hourly"]["time"] if m else []
    mapa = {x: j for j, x in enumerate(tm)}
    def gm(k):
        s = serie(m, k)
        return s[mapa[t[i]]] if s and t[i] in mapa and mapa[t[i]] < len(s) else None
    w = vv[i]; txt = "󰖝 %s%s" % (fmt(w, 0, ud), (flecha(dd[i]) if dd[i] is not None else ""))
    ola = gm("wave_height")
    if ola is not None: txt += " ≈%s" % fmt(ola, 1)
    tip = ["%s" % nombre, "",
           "%s: %s %s %s (%s %s %s)" % (L("Viento", "Wind", lang), fmt(w, 0, ud), u, (cardinal(dd[i]) if dd[i] is not None else ""),
                                       L("rachas", "gusts", lang), fmt(gg[i], 0, ud), u)]
    if ola is not None:
        tip.append("%s: %s m · %s s %s" % (L("Ola", "Waves", lang), fmt(ola, 1), fmt(gm("wave_period"), 0),
                                         (cardinal(gm("wave_direction")) if gm("wave_direction") is not None else "")))
        a = gm("sea_surface_temperature")
        if a is not None: tip.append("%s: %s °C" % (L("Agua", "Water", lang), fmt(a, 0)))
        h = serie(m, "sea_level_height_msl")
        if h:
            ev = [e for e in mareas(tm, h) if e[0] >= t[i]][:2]
            nom = {"▲": L("pleamar", "high", lang), "▼": L("bajamar", "low", lang)}
            for e in ev: tip.append("%s %s %s (%s m)" % (e[2], nom[e[2]], e[0][11:16], fmt(e[1], 1)))
    tip += ["", L("Orientativo: no sustituye al parte oficial.", "Indicative only: not a substitute for the official forecast.", lang)]
    return {"text": txt, "tooltip": "\n".join(tip)}

if __name__ == "__main__":
    modo = sys.argv[1]
    lat, lon, nombre, uni, lang = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
    if uni not in UREG: uni = "kn"
    try:
        d = datos(lat, lon, ttl=int(os.environ.get("NARANJOS_MAR_TTL", "1800")))
    except Exception as e:
        if modo == "barra": print(json.dumps({"text": ""})); sys.exit(0)
        print("sin conexión con Open-Meteo / no connection to Open-Meteo", file=sys.stderr); sys.exit(2)
    if modo == "barra":
        print(json.dumps(barra(d, nombre, uni, lang), ensure_ascii=False))
    else:
        paso = int(sys.argv[7]) if len(sys.argv) > 7 else 3
        cols = int(sys.argv[8]) if len(sys.argv) > 8 else shutil.get_terminal_size((100, 30)).columns
        print(tabla(d, nombre, uni, lang, paso, cols))
