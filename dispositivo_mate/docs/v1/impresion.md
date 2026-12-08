# Impresión: gramos, tiempos y costo

Generado por [`calculos/laminar.py`](../../calculos/laminar.py) laminando cada STL con **PrusaSlicer** (boquilla 0,4 mm, PETG a 240 °C / cama 80 °C, TPU a 225 °C / cama 50 °C).

> Tiempos para una impresora **moderna** (Prusa MK4, Bambu Lab P1/A1, Creality K1). En una **Ender 3** común, calculá el **doble**. El costo es solo el plástico (PETG a 22 €/kg, TPU a 35 €/kg).

## Etapa 0 · Prueba de tolerancias

| Pieza | Material | Copias | Relleno | Capa | Soportes | Plástico | Tiempo |
|---|---|---|---|---|---|---|---|
| Pieza de prueba | PETG | 1 | 20 % | 0.2 mm | no | 14 g | 0 h 48 min |
| **Total de la etapa** | | | | | | **14 g** | **0 h 48 min** |

## Etapa 1 · Banco de limpieza

| Pieza | Material | Copias | Relleno | Capa | Soportes | Plástico | Tiempo |
|---|---|---|---|---|---|---|---|
| Base del banco | PETG | 1 | 15 % | 0.28 mm | no | 146 g | 5 h 34 min |
| Columna del motor | PETG | 1 | 30 % | 0.2 mm | no | 27 g | 1 h 10 min |
| Asiento cónico | PETG | 1 | 30 % | 0.2 mm | no | 38 g | 2 h 03 min |
| Cubo del rotor | PETG | 1 | 100 % | 0.16 mm | no | 8 g | 0 h 31 min |
| Paleta mini (50 mm) | TPU | 3 | 100 % | 0.2 mm | no | 12 g | 0 h 59 min |
| Paleta corta (65 mm) | TPU | 3 | 100 % | 0.2 mm | no | 15 g | 1 h 16 min |
| Paleta media (80 mm) | TPU | 3 | 100 % | 0.2 mm | no | 19 g | 1 h 32 min |
| Paleta larga (100 mm) | TPU | 3 | 100 % | 0.2 mm | no | 23 g | 1 h 54 min |
| **Total de la etapa** | | | | | | **290 g** | **15 h 03 min** |

## Etapa 2 · Banco del dosificador

| Pieza | Material | Copias | Relleno | Capa | Soportes | Plástico | Tiempo |
|---|---|---|---|---|---|---|---|
| Tolva + tubo de prueba | PETG | 1 | 20 % | 0.2 mm | no | 53 g | 2 h 32 min |
| Sinfín de prueba | PETG | 1 | 100 % | 0.16 mm | sí | 35 g | 3 h 11 min |
| Soporte del N20 | PETG | 1 | 40 % | 0.2 mm | no | 10 g | 0 h 29 min |
| Base del banco | PETG | 1 | 15 % | 0.28 mm | no | 62 g | 2 h 05 min |
| **Total de la etapa** | | | | | | **160 g** | **8 h 18 min** |

## Etapa 3 · Equipo completo

| Pieza | Material | Copias | Relleno | Capa | Soportes | Plástico | Tiempo |
|---|---|---|---|---|---|---|---|
| Carcasa izquierda | PETG | 1 | 15 % | 0.28 mm | no | 710 g | 22 h 46 min |
| Carcasa derecha | PETG | 1 | 15 % | 0.28 mm | no | 643 g | 20 h 34 min |
| Techo izquierdo | PETG | 1 | 15 % | 0.2 mm | no | 80 g | 3 h 10 min |
| Techo derecho | PETG | 1 | 15 % | 0.2 mm | no | 106 g | 3 h 57 min |
| Tapa de limpieza | PETG | 1 | 20 % | 0.2 mm | no | 34 g | 1 h 19 min |
| Tolva (translúcida) | PETG | 1 | 0 % | 0.2 mm | no | 82 g | 3 h 07 min |
| Tapa de la tolva | PETG | 1 | 20 % | 0.2 mm | no | 24 g | 0 h 51 min |
| Cajón | PETG | 1 | 15 % | 0.28 mm | no | 98 g | 3 h 12 min |
| Rejilla del cajón | PETG | 1 | 20 % | 0.2 mm | no | 31 g | 2 h 44 min |
| Plato de carga | PETG | 1 | 30 % | 0.2 mm | no | 54 g | 3 h 41 min |
| Tubo del sinfín | PETG | 1 | 20 % | 0.2 mm | sí | 86 g | 4 h 01 min |
| Sinfín | PETG | 1 | 100 % | 0.16 mm | sí | 51 g | 4 h 42 min |
| Bandeja de electrónica | PETG | 1 | 20 % | 0.2 mm | no | 32 g | 2 h 03 min |
| Soporte del N20 | PETG | 1 | 40 % | 0.2 mm | no | 10 g | 0 h 29 min |
| **Total de la etapa** | | | | | | **2042 g** | **76 h 43 min** |

## Resumen

| Etapa | Plástico | Tiempo de impresión | Costo del plástico |
|---|---|---|---|
| 0 · Prueba de tolerancias | 14 g | 0 h 48 min | 0.31 € |
| 1 · Banco de limpieza | 290 g | 15 h 03 min | 7.28 € |
| 2 · Banco del dosificador | 160 g | 8 h 18 min | 3.52 € |
| 3 · Equipo completo | 2042 g | 76 h 43 min | 44.93 € |
| **Todo** | **2.51 kg** | **100 h 54 min** | **56.04 €** |

Las piezas de la etapa 1 (columna, asiento, cubo y paletas) se **vuelven a usar** en el equipo completo: no hace falta imprimirlas dos veces.
