"""
Analiza las pruebas reales anotadas en fabricacion/registro_pruebas.csv.

Uso:  python calculos/analizar_pruebas.py
- Limpieza: % de yerba retirada = (antes - después) / (antes - limpio). Meta: 90 %.
- Dosis: promedio, CV (meta < 15 %) y gramos por vuelta corregidos para el firmware (g=).
"""
import csv
import os
import statistics as st

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
ARCHIVO = os.path.join(RAIZ, "fabricacion", "registro_pruebas.csv")
GPV_FIRMWARE = 1.46          # el valor que tiene cargado el equipo (g=)
DOSIS_PEDIDA = 30.0


def num(x):
    try:
        return float(x.replace(",", "."))
    except (ValueError, AttributeError):
        return None


def main():
    filas = [f for f in csv.DictReader(open(ARCHIVO, encoding="utf-8")) if "EJEMPLO" not in (f.get("notas") or "")]
    limp = [f for f in filas if f["prueba"] == "limpieza"]
    dos = [f for f in filas if f["prueba"] == "dosis" and num(f["gramos_servidos"])]
    print(f"{len(filas)} pruebas anotadas\n")
    if limp:
        print("LIMPIEZA (meta 90 %)")
        grupos = {}
        for f in limp:
            a, d, l = num(f["peso_antes_g"]), num(f["peso_despues_g"]), num(f["peso_limpio_g"])
            if None in (a, d, l) or a <= l:
                continue
            grupos.setdefault((f["mate"], f["estado_yerba"], f["segundos"]), []).append((a - d) / (a - l) * 100)
        for (mate, est, seg), v in sorted(grupos.items()):
            m = st.mean(v)
            print(f"  {'OK ' if m >= 90 else 'MAL'} {mate:22s} {est:22s} {seg:>3s} s: {m:5.1f} %  ({len(v)} pruebas)")
    if dos:
        g = [num(f["gramos_servidos"]) for f in dos]
        m = st.mean(g)
        cv = st.stdev(g) / m * 100 if len(g) > 1 else 0
        trabas = sum(1 for f in dos if (f["trabo"] or "").strip().lower() in ("si", "sí"))
        print(f"\nDOSIS ({len(g)} cargas pedidas de {DOSIS_PEDIDA:.0f} g)")
        print(f"  promedio {m:.1f} g   CV {cv:.1f} % {'OK' if cv < 15 else 'MAL: bajá el paso del sinfín'}")
        print(f"  se trabó en {trabas} de {len(g)}")
        print(f"  -> escribí en el monitor serie:  g={GPV_FIRMWARE * m / DOSIS_PEDIDA:.3f}")


if __name__ == "__main__":
    main()
