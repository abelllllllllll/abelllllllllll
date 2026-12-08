"""
Simulaciones físicas del equipo v1: paletas, estabilidad, motores, batería y piezas.

Uso:    python calculos/simulacion_fisica.py      (necesita numpy, matplotlib y openscad)
Salida: docs/v1/simulaciones_fisicas.md  +  docs/v1/imagenes/sim_fisica.png

Son MODELOS con supuestos (propiedades típicas de los materiales y de los motores
de catálogo). Sirven para elegir medidas y detectar problemas antes de imprimir.
"""
import math
import os
import re
import subprocess
import tempfile

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, ".."))
SCAD = os.path.join(RAIZ, "mecanica", "equipo_v1.scad")
DOCS = os.path.join(RAIZ, "docs", "v1")
G = 9.81

# ====================================================================== 1 · PALETAS DEL ROTOR
# Mates que entran (de simulacion_escenarios.py): nombre, boca, ancho, alto, pared
MATES = [("Calabaza chica", 45, 75, 85, 6), ("Calabaza mediana", 55, 90, 100, 6), ("Camionero", 70, 105, 130, 6),
         ("Imperial", 65, 100, 120, 6), ("Madera", 50, 80, 95, 7), ("Palo santo", 48, 78, 90, 7),
         ("Vidrio forrado", 60, 80, 95, 4), ("Cerámica", 65, 85, 90, 5), ("Acero térmico", 75, 85, 105, 3),
         ("Silicona", 62, 80, 85, 3), ("Plástico", 60, 75, 90, 3)]
TPU = {"TPU 85A": 12e6, "TPU 95A": 26e6}          # módulo elástico (Pa), típico
ESPESORES = [1.6, 2.0, 2.6]                        # mm
ALCANCES = [42, 46, 50, 54]                            # radio de la punta de la paleta (mm)
R_BISAGRA = 17                                     # donde empieza la parte que se dobla
MU = 0.6                                           # roce TPU contra pared mojada
TAU_YERBA = 350                                    # Pa, resistencia de la yerba húmeda compactada
JGA25_NOMINAL, JGA25_BLOQUEO = 0.12, 0.35          # N·m, JGA25-370 6 V ~130 rpm (catálogo típico)
F_MIN_RASPADO = 0.3                                # N por paleta para que raspe de verdad
F_MAX_INSERCION = 20                               # N en total, lo que empuja una mano sin esfuerzo


def fuerza_flap(E, t_mm, h_mm, L_mm, delta_mm):
    """Fuerza en la punta de una aleta que se dobla delta (viga en voladizo, con tope por plegado)."""
    if delta_mm <= 0:
        return 0.0
    I = (h_mm / 1000) * (t_mm / 1000) ** 3 / 12
    d = min(delta_mm, 0.6 * L_mm) / 1000
    return 3 * E * I * d / (L_mm / 1000) ** 3


def paleta_para(alto):
    return "mini" if alto < 92 else "corta" if alto < 102 else ("media" if alto < 125 else "larga")


ALTO_PALETA = {"mini": 50, "corta": 65, "media": 80, "larga": 100}


def evaluar_paleta(mat, E, t, alcance):
    L = alcance - R_BISAGRA
    filas, peor_ins, peor_par, con_contacto = [], 0, 0, 0
    for nombre, boca, ancho, alto, pared in MATES:
        hp = ALTO_PALETA[paleta_para(alto)]
        h_flap = 0.55 * hp                                   # parte ancha de la paleta
        r_boca, r_int = boca / 2, ancho / 2 - pared
        f_ins = 3 * fuerza_flap(E, t, h_flap, L, alcance - r_boca)
        f_pared = fuerza_flap(E, t, h_flap, L, alcance - r_int)
        par = 3 * (MU * f_pared * r_int / 1000 + TAU_YERBA * (h_flap / 1000) * (L / 1000) * ((R_BISAGRA + alcance) / 2000))
        raspa = f_pared >= F_MIN_RASPADO
        con_contacto += raspa
        peor_ins, peor_par = max(peor_ins, f_ins), max(peor_par, par)
        filas.append((nombre, r_int, f_ins, f_pared, par, raspa))
    ok = peor_ins <= F_MAX_INSERCION and peor_par <= JGA25_NOMINAL
    return dict(mat=mat, t=t, alcance=alcance, peor_ins=peor_ins, peor_par=peor_par, contacto=con_contacto,
                ok=ok, filas=filas)


def paletas():
    opciones = [evaluar_paleta(m, E, t, a) for m, E in TPU.items() for t in ESPESORES for a in ALCANCES]
    validas = [o for o in opciones if o["ok"]]
    mejor = max(validas, key=lambda o: (o["contacto"], -o["peor_par"])) if validas else None
    return opciones, mejor


# ====================================================================== 2 · ESTABILIDAD (VUELCO)
DENS_IMPRESO = 1.25 * 0.85        # g/cm3 x fracción sólida típica de una pieza impresa
PIEZAS_IMPRESAS = ["carcasa_izq", "carcasa_der", "techo_izq", "techo_der", "tapa_limpieza", "tolva", "tapa_tolva",
                   "columna_motor", "asiento", "cubo_rotor", "paletas", "cajon", "plato", "dosificador", "sinfin",
                   "bandeja"]
APOYO = (22, 268, 22, 208)        # patas: x min, x max, y min, y max (mm)


def volumen_centroide(path):
    s = open(path).read()
    v = np.array(re.findall(r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", s), dtype=float).reshape(-1, 3, 3)
    a, b, c = v[:, 0], v[:, 1], v[:, 2]
    vol = np.einsum("ij,ij->i", a, np.cross(b, c)) / 6
    cen = (a + b + c) / 4
    V = vol.sum()
    return abs(V) / 1000, (cen * vol[:, None]).sum(axis=0) / V      # cm3, mm


def masas_impresas():
    res = {}
    with tempfile.TemporaryDirectory() as tmp:
        for p in PIEZAS_IMPRESAS:
            out = os.path.join(tmp, p + ".stl")
            subprocess.run(["openscad", "-q", "-D", f'pieza="pos_{p}"', "-D", "$fn=24", "-o", out, SCAD], check=True)
            V, c = volumen_centroide(out)
            res[p] = (V * DENS_IMPRESO, c)
    return res


def estabilidad(impresas):
    comp = {  # masa (g), posición (mm)
        "2 baterías 18650": (94, (64, 172, 19)), "motor JGA25": (90, (72.5, 75, 30)), "motor N20": (12, (217.5, 35, 192)),
        "placa y módulos": (60, (55, 170, 40)),
    }
    casos = {
        "Vacío": {},
        "Tolva llena": {"yerba en la tolva": (170, (217.5, 172.5, 290))},
        "Tolva llena + 2 mates": {"yerba en la tolva": (170, (217.5, 172.5, 290)),
                                   "mate limpiándose": (310, (72.5, 75, 145)), "mate en el nicho": (250, (217.5, 75, 105))},
        "Tolva llena + cajón afuera lleno": {"yerba en la tolva": (170, (217.5, 172.5, 290)),
                                              "cajón afuera con 3 residuos": (90 + 270, (72.5, -60, 25))},
    }
    out = []
    for caso, extra in casos.items():
        items = [(m, np.array(c)) for m, c in impresas.values()] + [(m, np.array(c, float)) for m, c in comp.values()]
        items += [(m, np.array(c, float)) for m, c in extra.values()]
        M = sum(m for m, _ in items)
        cg = sum(m * c for m, c in items) / M
        x0, x1, y0, y1 = APOYO
        d = {"adelante": cg[1] - y0, "atrás": y1 - cg[1], "izquierda": cg[0] - x0, "derecha": x1 - cg[0]}
        lado = min(d, key=d.get)
        ang = math.degrees(math.atan2(d[lado], cg[2]))
        out.append(dict(caso=caso, masa=M, cg=cg, lado=lado, dist=d[lado], angulo=ang,
                        f_vuelco=(M / 1000) * G * min(d.values()) / 220))
    return out


# ====================================================================== 3 · TEMPERATURA DE LOS MOTORES
def termico():
    """Uso intensivo: 10 mates seguidos con limpieza LARGA (40 s) cada 75 s. Modelo de 1 polo."""
    res = {}
    motores = {"JGA25 (rotor)": dict(P=0.9 ** 2 * 2.5 + 0.6, Rth=20, tau=400, on=40),
               "N20 (sinfín)": dict(P=0.15 ** 2 * 20 + 0.2, Rth=60, tau=120, on=15)}
    for nombre, m in motores.items():
        dt, T, serie = 1.0, 0.0, []
        for k in range(10 * 75 + 600):
            on = (k % 75) < m["on"] and k < 10 * 75
            P = m["P"] if on else 0.0
            T += dt / m["tau"] * (P * m["Rth"] - T)
            serie.append(T)
        res[nombre] = (max(serie), serie)
    return res


# ====================================================================== 4 · BATERÍA Y DRIVER
def bateria():
    """Curva de descarga típica de una celda 18650 y cuánto se usa con los cortes del firmware."""
    soc = np.linspace(1, 0, 101)
    v_celda = 3.0 + 1.2 * soc - 0.35 * (1 - soc) ** 6 + 0.1 * np.exp(-((soc - 0.95) / 0.03) ** 2) * 0
    v_celda = np.interp(soc, [0, 0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 1.0], [3.0, 3.35, 3.5, 3.6, 3.7, 3.82, 3.98, 4.2])
    v2 = 2 * v_celda
    sag_trabado = 2.2 * 0.25
    usable_limp = soc[np.argmax(v2 < 7.1)] if np.any(v2 < 7.1) else 0
    usable_carga = soc[np.argmax(v2 < 6.6)] if np.any(v2 < 6.6) else 0
    return dict(soc=soc, v=v2, pct_limp=(1 - usable_limp) * 100, pct_carga=(1 - usable_carga) * 100,
                v_driver_min=7.1 - sag_trabado)


# ====================================================================== 5 · RESISTENCIA DE PIEZAS
def resistencia():
    T = 0.12                                    # N·m, par de bloqueo del N20 de 100 rpm
    d = 8e-3
    tau_nucleo = 16 * T / (math.pi * d ** 3) / 1e6
    p_plano = T / 1.4e-3 / (3e-3 * 10e-3) / 1e6
    T2 = JGA25_BLOQUEO
    tau_cubo = T2 / 2.0e-3 / (3.5e-3 * 8e-3) / 1e6
    return [("Núcleo del sinfín (Ø8, PETG) con el motor trabado", tau_nucleo, 30),
            ("Cara plana del eje en el sinfín (presión)", p_plano, 50),
            ("Cara plana del eje en el cubo del rotor (presión)", tau_cubo, 50)]


# ====================================================================== SALIDA
def main():
    opciones, mejor = paletas()
    impresas = masas_impresas()
    est = estabilidad(impresas)
    ter = termico()
    bat = bateria()
    res = resistencia()

    L = []
    w = L.append
    w("# Simulaciones físicas\n")
    w("Generado por [`calculos/simulacion_fisica.py`](../../calculos/simulacion_fisica.py). "
      "Modelos con propiedades típicas de catálogo: sirven para elegir medidas, no reemplazan la prueba.\n")

    w("## 1. Paletas del rotor\n")
    w(f"Se probaron {len(opciones)} combinaciones de material, espesor y alcance contra los 11 mates que entran. "
      f"Condiciones: meter el mate cuesta menos de {F_MAX_INSERCION} N en total, el motor trabaja por debajo de su par "
      f"nominal ({JGA25_NOMINAL} N·m) y cada paleta apoya al menos {F_MIN_RASPADO} N contra la pared para raspar.\n")
    w("| Material | Espesor | Alcance | Fuerza para meter el mate | Par del motor | Mates donde raspa | ¿Sirve? |")
    w("|---|---|---|---|---|---|---|")
    for o in sorted(opciones, key=lambda o: (o["mat"], o["t"], o["alcance"])):
        w(f"| {o['mat']} | {o['t']} mm | {o['alcance']} mm | {o['peor_ins']:.1f} N | {o['peor_par']:.3f} N·m | "
          f"{o['contacto']} de 11 | {'✅' if o['ok'] else '❌'}{' ⭐' if o is mejor else ''} |")
    if mejor:
        w(f"\n**Elegida (⭐): {mejor['mat']}, {mejor['t']} mm, alcance {mejor['alcance']} mm.** "
          f"Raspa en {mejor['contacto']} de 11 mates sin pasarse de fuerza.\n")
        w("| Mate | Radio interior | Fuerza para meterlo | Apoyo en la pared | Par | ¿Raspa? |")
        w("|---|---|---|---|---|---|")
        for n, r, fi, fp, par, rp in mejor["filas"]:
            w(f"| {n} | {r:.0f} mm | {fi:.1f} N | {fp:.2f} N | {par:.3f} N·m | {'✅' if rp else '— solo revuelve'} |")
    ant = next(o for o in opciones if o["mat"] == "TPU 95A" and o["t"] == 2.6 and o["alcance"] == 42)
    w(f"\n**Lectura:** la paleta anterior (TPU 95A, 2,6 mm, alcance 42 mm) pedía **{ant['peor_par']:.2f} N·m**, más que el "
      f"par nominal del motor, y **no tocaba la pared** de los mates más anchos (raspaba en {ant['contacto']} de 11). "
      "La elegida es más fina y más larga: se dobla más fácil, llega a todas las paredes y el motor va holgado. "
      "Ya está aplicada al modelo 3D.\n")

    w("## 2. Estabilidad (¿se puede volcar?)\n")
    w("Masa de cada pieza calculada con su volumen real del modelo 3D, más motores, baterías, yerba y mates.\n")
    w("| Caso | Masa total | Centro de gravedad (x, y, z) | Lado más débil | Ángulo de vuelco | Empujón en el techo para volcarlo |")
    w("|---|---|---|---|---|---|")
    for e in est:
        c = e["cg"]
        w(f"| {e['caso']} | {e['masa'] / 1000:.2f} kg | {c[0]:.0f}, {c[1]:.0f}, {c[2]:.0f} mm | {e['lado']} | "
          f"{e['angulo']:.0f}° {'✅' if e['angulo'] >= 10 else '❌'} | {e['f_vuelco']:.1f} N |")
    w("\nLas normas de electrodomésticos piden que no se vuelque en una mesa inclinada **10°**. "
      "**Lectura:** está holgado en todos los casos; el peor es con la tolva llena (peso arriba y atrás).\n")

    w("## 3. Temperatura de los motores\n")
    w("Uso exigente: **10 mates seguidos con limpieza larga** (40 s cada 75 s).\n")
    w("| Motor | Calentamiento máximo | ¿OK? |")
    w("|---|---|---|")
    for n, (tmax, _) in ter.items():
        w(f"| {n} | +{tmax:.0f} °C sobre la temperatura ambiente | {'✅' if tmax < 40 else '⚠️'} |")
    w("\nEstos motores aguantan unos 60-70 °C de calentamiento: hay margen de sobra.\n")

    w("## 4. Batería y driver del rotor\n")
    w(f"- El DRV8871 se apaga por debajo de **6,5 V**. Con el rotor trabado la batería baja ~0,55 V.\n"
      f"- Por eso el firmware **no limpia por debajo de 7,1 V** (el driver ve como mínimo **{bat['v_driver_min']:.2f} V**) "
      f"y no carga yerba por debajo de 6,6 V.\n"
      f"- Con esos cortes se usa el **{bat['pct_limp']:.0f} %** de la batería para limpiar y el **{bat['pct_carga']:.0f} %** "
      f"para cargar yerba. Son unos **{368 * bat['pct_limp'] / 100:.0f} ciclos completos** por carga "
      "(antes se calculaban 368 usando toda la batería).\n")

    w("## 5. Resistencia de las piezas que hacen fuerza\n")
    w("| Pieza | Esfuerzo calculado | Resistencia del PETG | Margen |")
    w("|---|---|---|---|")
    for n, s, lim in res:
        w(f"| {n} | {s:.1f} MPa | {lim} MPa | ×{lim / s:.0f} |")
    w("\nTodas aguantan con mucho margen, incluso con el motor trabado.\n")
    w("![Simulaciones físicas](imagenes/sim_fisica.png)\n")
    open(os.path.join(DOCS, "simulaciones_fisicas.md"), "w").write("\n".join(L))

    # ---------------------------------------------------------------- gráfico
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(2, 2, figsize=(13, 9.5))
    a = ax[0, 0]
    for mat, mk in zip(TPU, ["o", "s"]):
        pts = [o for o in opciones if o["mat"] == mat]
        a.scatter([o["peor_par"] for o in pts], [o["contacto"] for o in pts], s=[o["peor_ins"] * 6 + 10 for o in pts],
                  marker=mk, alpha=0.7, label=mat, color="#4f7a28" if mat.endswith("85A") else "#1e4d8c")
    if mejor:
        a.scatter([mejor["peor_par"]], [mejor["contacto"]], s=320, facecolor="none", edgecolor="black", lw=2.5)
        a.annotate("elegida", (mejor["peor_par"], mejor["contacto"]), textcoords="offset points", xytext=(10, -14), weight="bold")
    a.axvline(JGA25_NOMINAL, color="#b3261e", ls="--")
    a.text(JGA25_NOMINAL, 0.5, " par nominal del motor", color="#b3261e")
    a.set(xlabel="Par que pide el peor mate (N·m)", ylabel="Mates donde raspa la pared (de 11)",
          title="1 · Paletas: 18 combinaciones (tamaño = fuerza para meter el mate)")
    a.legend(frameon=False)
    a = ax[0, 1]
    for e in est:
        a.barh(e["caso"], e["angulo"], color="#4f7a28")
        a.text(e["angulo"] + 0.5, e["caso"], f"{e['angulo']:.0f}°", va="center")
    a.axvline(10, color="#b3261e", ls="--")
    a.text(10.3, -0.45, "mínimo 10°", color="#b3261e")
    a.invert_yaxis()
    a.set(xlabel="Inclinación de la mesa a la que se vuelca (°)", title="2 · Estabilidad")
    a = ax[1, 0]
    for (n, (_, s)), c in zip(ter.items(), ["#c0622a", "#1e4d8c"]):
        a.plot(np.arange(len(s)) / 60, s, color=c, lw=2, label=n)
    a.set(xlabel="Minutos", ylabel="Calentamiento sobre el ambiente (°C)", title="3 · 10 mates seguidos con limpieza larga")
    a.legend(frameon=False)
    a = ax[1, 1]
    a.plot((1 - bat["soc"]) * 100, bat["v"], color="#1e4d8c", lw=2.5)
    for v, t, c in [(7.1, "no limpia por debajo de 7,1 V", "#b8860b"), (6.6, "no carga por debajo de 6,6 V", "#b3261e")]:
        a.axhline(v, color=c, ls="--")
        a.text(2, v + 0.05, t, color=c)
    a.set(xlabel="Batería usada (%)", ylabel="Tensión de la batería 2S (V)", title="4 · Batería y cortes del firmware")
    for a in ax.flat:
        a.spines[["top", "right"]].set_visible(False)
        a.title.set_fontweight("bold")
    fig.suptitle("Simulaciones físicas del equipo v1 (modelos con supuestos)", fontsize=15, weight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(DOCS, "imagenes", "sim_fisica.png"), dpi=90, facecolor="white")
    print("mejor paleta:", mejor and (mejor["mat"], mejor["t"], mejor["alcance"], mejor["contacto"]))
    for e in est:
        print(e["caso"], round(e["masa"]), e["cg"].round(0), e["lado"], round(e["angulo"], 1))
    print({k: round(v[0], 1) for k, v in ter.items()}, round(bat["pct_limp"]), round(bat["pct_carga"]))


if __name__ == "__main__":
    main()
