# Simulaciones físicas

Generado por [`calculos/simulacion_fisica.py`](../../calculos/simulacion_fisica.py). Modelos con propiedades típicas de catálogo: sirven para elegir medidas, no reemplazan la prueba.

## 1. Paletas del rotor

Se probaron 24 combinaciones de material, espesor y alcance contra los 11 mates que entran. Condiciones: meter el mate cuesta menos de 20 N en total, el motor trabaja por debajo de su par nominal (0.12 N·m) y cada paleta apoya al menos 0.3 N contra la pared para raspar.

| Material | Espesor | Alcance | Fuerza para meter el mate | Par del motor | Mates donde raspa | ¿Sirve? |
|---|---|---|---|---|---|---|
| TPU 85A | 1.6 mm | 42 mm | 1.3 N | 0.043 N·m | 0 de 11 | ✅ |
| TPU 85A | 1.6 mm | 46 mm | 0.9 N | 0.053 N·m | 0 de 11 | ✅ |
| TPU 85A | 1.6 mm | 50 mm | 0.8 N | 0.069 N·m | 0 de 11 | ✅ |
| TPU 85A | 1.6 mm | 54 mm | 0.8 N | 0.084 N·m | 0 de 11 | ✅ |
| TPU 85A | 2.0 mm | 42 mm | 2.5 N | 0.057 N·m | 5 de 11 | ✅ |
| TPU 85A | 2.0 mm | 46 mm | 1.8 N | 0.062 N·m | 5 de 11 | ✅ |
| TPU 85A | 2.0 mm | 50 mm | 1.7 N | 0.075 N·m | 5 de 11 | ✅ |
| TPU 85A | 2.0 mm | 54 mm | 1.5 N | 0.092 N·m | 3 de 11 | ✅ |
| TPU 85A | 2.6 mm | 42 mm | 5.4 N | 0.092 N·m | 9 de 11 | ✅ |
| TPU 85A | 2.6 mm | 46 mm | 4.0 N | 0.094 N·m | 9 de 11 | ✅ |
| TPU 85A | 2.6 mm | 50 mm | 3.6 N | 0.099 N·m | 10 de 11 | ✅ |
| TPU 85A | 2.6 mm | 54 mm | 3.3 N | 0.112 N·m | 11 de 11 | ✅ |
| TPU 95A | 1.6 mm | 42 mm | 2.7 N | 0.060 N·m | 5 de 11 | ✅ |
| TPU 95A | 1.6 mm | 46 mm | 2.0 N | 0.064 N·m | 6 de 11 | ✅ |
| TPU 95A | 1.6 mm | 50 mm | 1.8 N | 0.076 N·m | 6 de 11 | ✅ |
| TPU 95A | 1.6 mm | 54 mm | 1.6 N | 0.094 N·m | 5 de 11 | ✅ |
| TPU 95A | 2.0 mm | 42 mm | 5.4 N | 0.091 N·m | 9 de 11 | ✅ |
| TPU 95A | 2.0 mm | 46 mm | 4.0 N | 0.093 N·m | 9 de 11 | ✅ |
| TPU 95A | 2.0 mm | 50 mm | 3.6 N | 0.099 N·m | 10 de 11 | ✅ |
| TPU 95A | 2.0 mm | 54 mm | 3.2 N | 0.111 N·m | 11 de 11 | ✅ ⭐ |
| TPU 95A | 2.6 mm | 42 mm | 11.8 N | 0.167 N·m | 9 de 11 | ❌ |
| TPU 95A | 2.6 mm | 46 mm | 8.7 N | 0.164 N·m | 10 de 11 | ❌ |
| TPU 95A | 2.6 mm | 50 mm | 7.9 N | 0.156 N·m | 11 de 11 | ❌ |
| TPU 95A | 2.6 mm | 54 mm | 7.1 N | 0.163 N·m | 11 de 11 | ❌ |

**Elegida (⭐): TPU 95A, 2.0 mm, alcance 54 mm.** Raspa en 11 de 11 mates sin pasarse de fuerza.

| Mate | Radio interior | Fuerza para meterlo | Apoyo en la pared | Par | ¿Raspa? |
|---|---|---|---|---|---|
| Calabaza chica | 32 mm | 1.9 N | 0.63 N | 0.073 N·m | ✅ |
| Calabaza mediana | 39 mm | 2.4 N | 0.55 N | 0.088 N·m | ✅ |
| Camionero | 46 mm | 3.2 N | 0.42 N | 0.111 N·m | ✅ |
| Imperial | 44 mm | 2.9 N | 0.45 N | 0.096 N·m | ✅ |
| Madera | 33 mm | 2.4 N | 0.77 N | 0.095 N·m | ✅ |
| Palo santo | 32 mm | 1.9 N | 0.62 N | 0.074 N·m | ✅ |
| Vidrio forrado | 36 mm | 2.4 N | 0.66 N | 0.092 N·m | ✅ |
| Cerámica | 38 mm | 1.8 N | 0.47 N | 0.069 N·m | ✅ |
| Acero térmico | 40 mm | 2.2 N | 0.65 N | 0.107 N·m | ✅ |
| Silicona | 37 mm | 1.9 N | 0.48 N | 0.070 N·m | ✅ |
| Plástico | 34 mm | 1.9 N | 0.55 N | 0.072 N·m | ✅ |

**Lectura:** la paleta anterior (TPU 95A, 2,6 mm, alcance 42 mm) pedía **0.17 N·m**, más que el par nominal del motor, y **no tocaba la pared** de los mates más anchos (raspaba en 9 de 11). La elegida es más fina y más larga: se dobla más fácil, llega a todas las paredes y el motor va holgado. Ya está aplicada al modelo 3D.

## 2. Estabilidad (¿se puede volcar?)

Masa de cada pieza calculada con su volumen real del modelo 3D, más motores, baterías, yerba y mates.

| Caso | Masa total | Centro de gravedad (x, y, z) | Lado más débil | Ángulo de vuelco | Empujón en el techo para volcarlo |
|---|---|---|---|---|---|
| Vacío | 2.23 kg | 136, 123, 104 mm | atrás | 39° ✅ | 8.4 N |
| Tolva llena | 2.40 kg | 142, 127, 118 mm | atrás | 35° ✅ | 8.7 N |
| Tolva llena + 2 mates | 2.96 kg | 141, 117, 119 mm | atrás | 37° ✅ | 12.0 N |
| Tolva llena + cajón afuera lleno | 2.76 kg | 133, 102, 106 mm | adelante | 37° ✅ | 9.9 N |

Las normas de electrodomésticos piden que no se vuelque en una mesa inclinada **10°**. **Lectura:** está holgado en todos los casos; el peor es con la tolva llena (peso arriba y atrás).

## 3. Temperatura de los motores

Uso exigente: **10 mates seguidos con limpieza larga** (40 s cada 75 s).

| Motor | Calentamiento máximo | ¿OK? |
|---|---|---|
| JGA25 (rotor) | +25 °C sobre la temperatura ambiente | ✅ |
| N20 (sinfín) | +10 °C sobre la temperatura ambiente | ✅ |

Estos motores aguantan unos 60-70 °C de calentamiento: hay margen de sobra.

## 4. Batería y driver del rotor

- El DRV8871 se apaga por debajo de **6,5 V**. Con el rotor trabado la batería baja ~0,55 V.
- Por eso el firmware **no limpia por debajo de 7,1 V** (el driver ve como mínimo **6.55 V**) y no carga yerba por debajo de 6,6 V.
- Con esos cortes se usa el **86 %** de la batería para limpiar y el **96 %** para cargar yerba. Son unos **316 ciclos completos** por carga (antes se calculaban 368 usando toda la batería).

## 5. Resistencia de las piezas que hacen fuerza

| Pieza | Esfuerzo calculado | Resistencia del PETG | Margen |
|---|---|---|---|
| Núcleo del sinfín (Ø8, PETG) con el motor trabado | 1.2 MPa | 30 MPa | ×25 |
| Cara plana del eje en el sinfín (presión) | 2.9 MPa | 50 MPa | ×18 |
| Cara plana del eje en el cubo del rotor (presión) | 6.2 MPa | 50 MPa | ×8 |

Todas aguantan con mucho margen, incluso con el motor trabado.

![Simulaciones físicas](imagenes/sim_fisica.png)
