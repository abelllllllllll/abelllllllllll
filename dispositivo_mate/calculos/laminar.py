"""
Lamina (prepara para imprimir) todas las piezas con PrusaSlicer y calcula gramos, tiempo y costo.

Uso:    python calculos/laminar.py          (necesita prusa-slicer en el PATH)
Salida: docs/v1/impresion.md

Los tiempos son para una impresora moderna (tipo Prusa MK4, Bambu Lab P1/A1, Creality K1):
en una Ender 3 común calculá el doble. Los STL ya están acostados en la posición de impresión.
"""
import os
import re
import subprocess
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, ".."))
V1 = os.path.join(RAIZ, "mecanica", "stl_v1")
BANCO = os.path.join(RAIZ, "mecanica", "stl")

COMUN = ["--bed-shape", "0x0,256x0,256x256,0x256", "--max-print-height", "256", "--nozzle-diameter", "0.4",
         "--filament-diameter", "1.75", "--center", "128,128", "--gcode-flavor", "marlin2",
         "--perimeter-speed", "90", "--external-perimeter-speed", "60", "--infill-speed", "140",
         "--solid-infill-speed", "110", "--top-solid-infill-speed", "70", "--travel-speed", "250",
         "--first-layer-speed", "30", "--machine-max-acceleration-extruding", "4000",
         "--machine-max-acceleration-x", "4000", "--machine-max-acceleration-y", "4000",
         "--default-acceleration", "3000"]
MATERIAL = {
    "PETG": ["--filament-type", "PETG", "--temperature", "240", "--first-layer-temperature", "240",
             "--bed-temperature", "80", "--first-layer-bed-temperature", "80", "--filament-density", "1.27",
             "--filament-cost", "22", "--filament-max-volumetric-speed", "12"],
    "TPU": ["--filament-type", "FLEX", "--temperature", "225", "--first-layer-temperature", "225",
            "--bed-temperature", "50", "--first-layer-bed-temperature", "50", "--filament-density", "1.21",
            "--filament-cost", "35", "--filament-max-volumetric-speed", "3"],
}
# etapa, archivo, nombre, material, copias, relleno %, paredes, soportes, capa
PIEZAS = [
    ("0 · Prueba de tolerancias", f"{V1}/pieza_prueba.stl", "Pieza de prueba", "PETG", 1, 20, 3, False, 0.2),
    ("1 · Banco de limpieza", f"{V1}/banco_limpieza.stl", "Base del banco", "PETG", 1, 15, 3, False, 0.28),
    ("1 · Banco de limpieza", f"{V1}/columna_motor.stl", "Columna del motor", "PETG", 1, 30, 4, False, 0.2),
    ("1 · Banco de limpieza", f"{V1}/asiento.stl", "Asiento cónico", "PETG", 1, 30, 3, False, 0.2),
    ("1 · Banco de limpieza", f"{V1}/cubo_rotor.stl", "Cubo del rotor", "PETG", 1, 100, 4, False, 0.16),
    ("1 · Banco de limpieza", f"{V1}/paleta_mini.stl", "Paleta mini (50 mm)", "TPU", 3, 100, 2, False, 0.2),
    ("1 · Banco de limpieza", f"{V1}/paleta_corta.stl", "Paleta corta (65 mm)", "TPU", 3, 100, 2, False, 0.2),
    ("1 · Banco de limpieza", f"{V1}/paleta_media.stl", "Paleta media (80 mm)", "TPU", 3, 100, 2, False, 0.2),
    ("1 · Banco de limpieza", f"{V1}/paleta_larga.stl", "Paleta larga (100 mm)", "TPU", 3, 100, 2, False, 0.2),
    ("2 · Banco del dosificador", f"{BANCO}/cuerpo_dosificador.stl", "Tolva + tubo de prueba", "PETG", 1, 20, 3, False, 0.2),
    ("2 · Banco del dosificador", f"{BANCO}/sinfin.stl", "Sinfín de prueba", "PETG", 1, 100, 3, True, 0.16),
    ("2 · Banco del dosificador", f"{BANCO}/soporte_motor.stl", "Soporte del N20", "PETG", 1, 40, 3, False, 0.2),
    ("2 · Banco del dosificador", f"{BANCO}/base_banco.stl", "Base del banco", "PETG", 1, 15, 3, False, 0.28),
    ("3 · Equipo completo", f"{V1}/carcasa_izq.stl", "Carcasa izquierda", "PETG", 1, 15, 3, False, 0.28),
    ("3 · Equipo completo", f"{V1}/carcasa_der.stl", "Carcasa derecha", "PETG", 1, 15, 3, False, 0.28),
    ("3 · Equipo completo", f"{V1}/techo_izq.stl", "Techo izquierdo", "PETG", 1, 15, 3, False, 0.2),
    ("3 · Equipo completo", f"{V1}/techo_der.stl", "Techo derecho", "PETG", 1, 15, 3, False, 0.2),
    ("3 · Equipo completo", f"{V1}/tapa_limpieza.stl", "Tapa de limpieza", "PETG", 1, 20, 3, False, 0.2),
    ("3 · Equipo completo", f"{V1}/tolva.stl", "Tolva (translúcida)", "PETG", 1, 0, 2, False, 0.2),
    ("3 · Equipo completo", f"{V1}/tapa_tolva.stl", "Tapa de la tolva", "PETG", 1, 20, 3, False, 0.2),
    ("3 · Equipo completo", f"{V1}/cajon.stl", "Cajón", "PETG", 1, 15, 3, False, 0.28),
    ("3 · Equipo completo", f"{V1}/rejilla_cajon.stl", "Rejilla del cajón", "PETG", 1, 20, 3, False, 0.2),
    ("3 · Equipo completo", f"{V1}/plato.stl", "Plato de carga", "PETG", 1, 30, 3, False, 0.2),
    ("3 · Equipo completo", f"{V1}/dosificador.stl", "Tubo del sinfín", "PETG", 1, 20, 3, True, 0.2),
    ("3 · Equipo completo", f"{V1}/sinfin_v1.stl", "Sinfín", "PETG", 1, 100, 3, True, 0.16),
    ("3 · Equipo completo", f"{V1}/bandeja.stl", "Bandeja de electrónica", "PETG", 1, 20, 3, False, 0.2),
    ("3 · Equipo completo", f"{BANCO}/soporte_motor.stl", "Soporte del N20", "PETG", 1, 40, 3, False, 0.2),
]


def tiempo_a_min(t):
    m = 0
    for v, u in re.findall(r"(\d+)([dhms])", t):
        m += int(v) * {"d": 1440, "h": 60, "m": 1, "s": 1 / 60}[u]
    return m


def laminar(path, material, relleno, paredes, soportes, capa):
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "p.gcode")
        args = ["prusa-slicer", "--export-gcode", *COMUN, *MATERIAL[material], "--fill-density", f"{relleno}%",
                "--perimeters", str(paredes), "--layer-height", str(capa), "--first-layer-height", "0.2",
                "--top-solid-layers", "5", "--bottom-solid-layers", "4", "-o", out, path]
        if soportes:
            args[1:1] = ["--support-material", "--support-material-auto", "--support-material-threshold", "40"]
        if relleno == 100:
            args[1:1] = ["--fill-pattern", "rectilinear"]
        if relleno == 0:
            args[1:1] = ["--top-solid-layers", "0"]
        r = subprocess.run(args, capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            raise RuntimeError(r.stdout[-500:] + r.stderr[-500:])
        g = open(out).read()
    gramos = float(re.search(r"total filament used \[g\] = ([\d.]+)", g).group(1))
    t = re.search(r"estimated printing time \(normal mode\) = ([^\n]+)", g).group(1)
    return gramos, tiempo_a_min(t)


def hm(m):
    return f"{int(m // 60)} h {int(m % 60):02d} min"


def main():
    filas = []
    for etapa, path, nombre, mat, n, rel, par, sop, capa in PIEZAS:
        g, t = laminar(path, mat, rel, par, sop, capa)
        precio = (22 if mat == "PETG" else 35) / 1000
        filas.append((etapa, nombre, mat, n, rel, sop, capa, g * n, t * n, g * n * precio))
        print(f"{nombre:28s} {g * n:7.1f} g  {hm(t * n)}")

    L = ["# Impresión: gramos, tiempos y costo\n",
         "Generado por [`calculos/laminar.py`](../../calculos/laminar.py) laminando cada STL con **PrusaSlicer** "
         "(boquilla 0,4 mm, PETG a 240 °C / cama 80 °C, TPU a 225 °C / cama 50 °C).\n",
         "> Tiempos para una impresora **moderna** (Prusa MK4, Bambu Lab P1/A1, Creality K1). "
         "En una **Ender 3** común, calculá el **doble**. El costo es solo el plástico (PETG a 22 €/kg, TPU a 35 €/kg).\n"]
    etapas = []
    for f in filas:
        if f[0] not in etapas:
            etapas.append(f[0])
    tot_g = tot_t = tot_c = 0
    resumen = []
    for e in etapas:
        fe = [f for f in filas if f[0] == e]
        g, t, c = sum(f[7] for f in fe), sum(f[8] for f in fe), sum(f[9] for f in fe)
        tot_g, tot_t, tot_c = tot_g + g, tot_t + t, tot_c + c
        resumen.append((e, g, t, c))
        L.append(f"## Etapa {e}\n")
        L.append("| Pieza | Material | Copias | Relleno | Capa | Soportes | Plástico | Tiempo |")
        L.append("|---|---|---|---|---|---|---|---|")
        for _, nombre, mat, n, rel, sop, capa, gg, tt, _ in fe:
            L.append(f"| {nombre} | {mat} | {n} | {rel} % | {capa} mm | {'sí' if sop else 'no'} | {gg:.0f} g | {hm(tt)} |")
        L.append(f"| **Total de la etapa** | | | | | | **{g:.0f} g** | **{hm(t)}** |\n")
    L.append("## Resumen\n")
    L.append("| Etapa | Plástico | Tiempo de impresión | Costo del plástico |")
    L.append("|---|---|---|---|")
    for e, g, t, c in resumen:
        L.append(f"| {e} | {g:.0f} g | {hm(t)} | {c:.2f} € |")
    L.append(f"| **Todo** | **{tot_g / 1000:.2f} kg** | **{hm(tot_t)}** | **{tot_c:.2f} €** |\n")
    L.append("Las piezas de la etapa 1 (columna, asiento, cubo y paletas) se **vuelven a usar** en el equipo "
             "completo: no hace falta imprimirlas dos veces.\n")
    open(os.path.join(RAIZ, "docs", "v1", "impresion.md"), "w").write("\n".join(L))
    print(f"TOTAL {tot_g:.0f} g  {hm(tot_t)}  {tot_c:.2f} EUR")


if __name__ == "__main__":
    main()
