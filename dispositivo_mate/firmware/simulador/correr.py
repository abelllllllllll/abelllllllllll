"""Compila el simulador del firmware y corre todos los escenarios.  Uso: python3 correr.py [--log]"""
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ESCENARIOS = ["ciclo_normal", "limpieza_larga", "solo_carga", "tapa_abierta_limpiando", "cancelar_carga",
              "atasco_pasajero", "atasco_permanente", "rotor_bloqueado", "tolva_vacia", "bateria_baja",
              "bateria_justa_driver", "bateria_limite_ok", "tolva_vacia_desde_el_inicio", "sin_falsas_alarmas", "cambio_de_dosis", "dormir", "calibracion", "calibracion_desde_listo",
              "espera_sin_respuesta", "rebote_del_boton", "uso_seguido"]

binario = os.path.join(AQUI, "sim")
subprocess.run(["g++", "-std=c++17", "-O2", "-Wall", "-I", AQUI, os.path.join(AQUI, "escenarios.cpp"), "-o", binario],
               check=True)
ok = 0
salida = []
for e in ESCENARIOS:
    args = [binario, e] + (["log"] if "--log" in sys.argv else [])
    r = subprocess.run(args, capture_output=True, text=True, timeout=120)
    cab, _, det = r.stdout.partition("\n")
    estado, nombre, t = cab.split("|")
    ok += estado == "OK"
    salida.append(f"{'✅' if estado == 'OK' else '❌'} {nombre}  ({float(t):.0f} s simulados)\n{det}")
print("\n".join(salida))
print(f"{ok}/{len(ESCENARIOS)} escenarios OK")
os.remove(binario)
sys.exit(0 if ok == len(ESCENARIOS) else 1)
