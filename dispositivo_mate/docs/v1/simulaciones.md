# Simulaciones con todos los mates, yerbas y aguas

Generado por [`calculos/simulacion_escenarios.py`](../../calculos/simulacion_escenarios.py). Para rehacerlo: `python calculos/simulacion_escenarios.py`.

> **Son modelos con supuestos, no mediciones.** Los catálogos de mates y yerbas usan medidas típicas.
> Lo que más vale de estas tablas es el **orden** (qué anda mejor y qué peor) y los **límites**
> (qué no entra). Los porcentajes exactos se confirman con el equipo armado.

## 1. ¿Qué mates entran?

| Mate | Boca | Ancho | Alto | ¿Entra? | Paleta | Dosis sugerida | Observaciones |
|---|---|---|---|---|---|---|---|
| Calabaza chica (porongo) | 45 mm | 75 mm | 85 mm | ✅ | mini | 18 g | — |
| Calabaza mediana | 55 mm | 90 mm | 100 mm | ✅ | corta | 26 g | — |
| Camionero | 70 mm | 105 mm | 130 mm | ✅ | larga | 40 g | — |
| Imperial | 65 mm | 100 mm | 120 mm | ✅ | media | 36 g | — |
| Torpedo | 60 mm | 85 mm | 140 mm | ❌ | larga | 36 g | boca arriba choca con la salida de yerba |
| Uruguayo boca ancha | 85 mm | 120 mm | 120 mm | ❌ | media | 54 g | no pasa por la boca de arriba (115 mm); no entra en el nicho de carga |
| Madera (algarrobo) | 50 mm | 80 mm | 95 mm | ✅ | corta | 22 g | — |
| Palo santo | 48 mm | 78 mm | 90 mm | ✅ | mini | 19 g | — |
| Vidrio forrado | 60 mm | 80 mm | 95 mm | ✅ | corta | 24 g | — |
| Cerámica / enlozado | 65 mm | 85 mm | 90 mm | ✅ | mini | 26 g | — |
| Acero térmico | 75 mm | 85 mm | 105 mm | ✅ | media | 29 g | — |
| Silicona | 62 mm | 80 mm | 85 mm | ✅ | mini | 23 g | — |
| Plástico (mate listo) | 60 mm | 75 mm | 90 mm | ✅ | mini | 22 g | — |
| Guampa (cuerno, tereré) | 55 mm | 65 mm | 150 mm | ❌ | larga | 30 g | boca abajo choca con la tapa; boca arriba choca con la salida de yerba; no se para solo (base redonda) |

**11 de 14 tipos entran sin cambios.** La dosis sugerida llena el 40 % del volumen del mate; se cambia con `d=<gramos>`.

## 2. Limpieza: mate × estado de la yerba usada

Porcentaje de yerba retirada con la limpieza **normal de 20 s** y, entre paréntesis, con la **larga de 40 s** (escenario base). Meta: **90 %**.

| Mate | Recién usado, agua caliente | Tereré recién usado (agua fría) | Lavado, con mucha agua | Reposado 2 horas | Mate dulce (azúcar o miel) | Con jugo (tereré con jugo) | Seco de un día | Seco de varios días |
|---|---|---|---|---|---|---|---|---|
| Calabaza chica (porongo) | ✅ 92 % (98 %) | ✅ 92 % (98 %) | ✅ 95 % (98 %) | ⚠️ 86 % (96 %) | ⚠️ 76 % (93 %) | ⚠️ 80 % (94 %) | ❌ 69 % (89 %) | ❌ 53 % (75 %) |
| Calabaza mediana | ✅ 93 % (98 %) | ✅ 93 % (98 %) | ✅ 96 % (98 %) | ⚠️ 87 % (97 %) | ⚠️ 77 % (93 %) | ⚠️ 81 % (95 %) | ❌ 70 % (89 %) | ❌ 53 % (76 %) |
| Camionero | ✅ 95 % (99 %) | ✅ 95 % (99 %) | ✅ 97 % (100 %) | ⚠️ 89 % (98 %) | ⚠️ 80 % (95 %) | ⚠️ 84 % (97 %) | ⚠️ 73 % (92 %) | ❌ 56 % (79 %) |
| Imperial | ✅ 92 % (98 %) | ✅ 92 % (98 %) | ✅ 95 % (98 %) | ⚠️ 86 % (96 %) | ⚠️ 76 % (92 %) | ⚠️ 80 % (94 %) | ❌ 69 % (88 %) | ❌ 52 % (75 %) |
| Madera (algarrobo) | ✅ 95 % (99 %) | ✅ 95 % (99 %) | ✅ 97 % (99 %) | ✅ 90 % (98 %) | ⚠️ 81 % (95 %) | ⚠️ 84 % (97 %) | ⚠️ 74 % (92 %) | ❌ 57 % (80 %) |
| Palo santo | ✅ 91 % (97 %) | ✅ 91 % (97 %) | ✅ 94 % (97 %) | ⚠️ 85 % (95 %) | ⚠️ 75 % (91 %) | ⚠️ 79 % (93 %) | ❌ 68 % (87 %) | ❌ 51 % (74 %) |
| Vidrio forrado | ✅ 99 % (99 %) | ✅ 99 % (99 %) | ✅ 99 % (99 %) | ✅ 97 % (99 %) | ✅ 93 % (99 %) | ✅ 95 % (99 %) | ⚠️ 89 % (98 %) | ⚠️ 74 % (92 %) |
| Cerámica / enlozado | ✅ 96 % (97 %) | ✅ 96 % (97 %) | ✅ 97 % (97 %) | ✅ 94 % (97 %) | ⚠️ 88 % (96 %) | ✅ 90 % (97 %) | ⚠️ 83 % (95 %) | ❌ 67 % (87 %) |
| Acero térmico | ✅ 100 % (100 %) | ✅ 100 % (100 %) | ✅ 100 % (100 %) | ✅ 98 % (100 %) | ✅ 95 % (100 %) | ✅ 96 % (100 %) | ✅ 91 % (99 %) | ⚠️ 77 % (94 %) |
| Silicona | ✅ 98 % (98 %) | ✅ 98 % (98 %) | ✅ 98 % (98 %) | ✅ 96 % (98 %) | ✅ 92 % (98 %) | ✅ 94 % (98 %) | ⚠️ 88 % (97 %) | ⚠️ 75 % (92 %) |
| Plástico (mate listo) | ✅ 95 % (97 %) | ✅ 95 % (97 %) | ✅ 97 % (97 %) | ✅ 92 % (97 %) | ⚠️ 85 % (95 %) | ⚠️ 88 % (96 %) | ⚠️ 79 % (93 %) | ❌ 63 % (84 %) |

Segundos necesarios para llegar al 90 % (promedio de todos los mates que entran):

| Estado de la yerba | Optimista | Base | Pesimista |
|---|---|---|---|
| Recién usado, agua caliente | 7 s | 15 s | 30 s |
| Tereré recién usado (agua fría) | 7 s | 15 s | 30 s |
| Lavado, con mucha agua | 6 s | 11 s | 23 s |
| Reposado 2 horas | 10 s | 20 s | 40 s |
| Mate dulce (azúcar o miel) | 14 s | 29 s | 58 s |
| Con jugo (tereré con jugo) | 13 s | 25 s | 51 s |
| Seco de un día | 18 s | 36 s | 72 s |
| Seco de varios días | 29 s | 59 s | 117 s |

✅ llega con la limpieza normal · ⚠️ llega con la limpieza larga · ❌ no llega ni con la larga.

**Lectura:** los mates **lisos** (vidrio, cerámica, acero, silicona) salen limpios casi siempre. Los **porosos** (calabaza, madera) llegan justo con yerba recién usada y necesitan la **limpieza larga** si la yerba reposó, es dulce o se secó. La yerba **seca de varios días** no sale bien de un mate poroso: ahí hay que mojarla un minuto antes o limpiar a mano. Por eso la limpieza normal pasó de 15 a 20 s.

## 3. Dosificación con cada tipo de yerba (carga de 30 g)

| Yerba | g por vuelta | Vueltas | Tiempo | Variación (CV) | Se traba y se destraba solo | Bloqueo real | Hace puente en la tolva | Cebadas por tolva |
|---|---|---|---|---|---|---|---|---|
| Tradicional con palo | 1.46 | 20 | 14 s | 5.6 % | 1 de cada 25 | 1 de cada 497 | 1 % | 5.6 |
| Despalada (sin palo) | 1.63 | 18 | 13 s | 5.0 % | casi nunca | casi nunca | 1 % | 6.2 |
| Suave / bajo polvo | 1.32 | 23 | 16 s | 5.7 % | 1 de cada 10 | 1 de cada 193 | 0 % | 5.2 |
| Compuesta con hierbas | 1.29 | 23 | 16 s | 5.5 % | 1 de cada 9 | 1 de cada 181 | 2 % | 5.0 |
| Barbacuá / estacionada | 1.36 | 22 | 16 s | 5.9 % | 1 de cada 7 | 1 de cada 136 | 1 % | 5.4 |
| Para tereré (gruesa) | 1.19 | 25 | 18 s | 5.7 % | 1 de cada 5 | 1 de cada 93 | 0 % | 4.9 |
| Orgánica hoja gruesa | 1.18 | 25 | 18 s | 5.2 % | 1 de cada 13 | 1 de cada 256 | 0 % | 4.7 |
| Uruguaya (fina, sin palo) | 1.99 | 15 | 11 s | 5.1 % | casi nunca | casi nunca | 9 % | 7.1 |
| Chimarrão (brasileña) | 2.31 | 13 | 9 s | 5.6 % | casi nunca | casi nunca | 23 % | 7.8 |

**Lectura:** todas quedan muy por debajo del 15 % de variación. Hay dos familias con problemas distintos:
- **Yerbas gruesas con palo largo** (tereré, barbacuá): más atascos. El programa retrocede y sigue.
- **Yerbas muy finas** (uruguaya, chimarrão): no se traban, pero **hacen puente en la tolva** y dan más gramos por vuelta. Para ellas hace falta un **agitador** en la tolva y recalibrar (`g=`).

## 4. Agua y residuos

| Estado de la yerba | Peso del residuo | Volumen | Agua que escurre | Vaciar el cajón cada |
|---|---|---|---|---|
| Recién usado, agua caliente | 90 g | 164 cm³ | 15 ml | 3.2 ciclos |
| Tereré recién usado (agua fría) | 78 g | 142 cm³ | 25 ml | 3.7 ciclos |
| Lavado, con mucha agua | 99 g | 180 cm³ | 40 ml | 2.9 ciclos |
| Reposado 2 horas | 87 g | 158 cm³ | 5 ml | 3.3 ciclos |
| Mate dulce (azúcar o miel) | 90 g | 164 cm³ | 12 ml | 3.2 ciclos |
| Con jugo (tereré con jugo) | 84 g | 153 cm³ | 25 ml | 3.4 ciclos |
| Seco de un día | 48 g | 87 cm³ | 0 ml | 6.0 ciclos |
| Seco de varios días | 36 g | 65 cm³ | 0 ml | 7.9 ciclos |

**Lectura:** el cajón alcanza para **3 a 5 mates** mojados. El peor caso de agua es el mate lavado (**40 ml** por ciclo): en 3 ciclos son más de 100 ml sueltos. El cajón tiene que ser **estanco** (sin la ranura abierta abajo) o llevar una **rejilla con bandeja** para el agua.

## 5. Tolerancias de impresión

Probabilidad de que una pieza impresa quede mal por el error normal de una impresora (±0,15 mm).

| Encastre | Roza o no entra | Queda flojo |
|---|---|---|
| Sinfín dentro del tubo (0,8 mm por lado) | 0.2 % | 0.0 % |
| Tapa de limpieza en su rebaje (0,3 mm) | 7.0 % | 3.9 % |
| Cajón en su boca (0,5 mm) | 3.0 % | 2.9 % |
| Eje del motor en el sinfín (0,125 mm) | 3.1 % | 3.1 % |
| Tolva sobre el cuello (0,3 mm) | 7.0 % | 3.9 % |

**Lectura:** el punto fino es el **eje del motor en el sinfín**: conviene imprimir primero una pieza de prueba chica con el agujero y ajustar `holgura` antes de imprimir el sinfín entero.

## 6. Un año de uso (3 mates por día)

| Yerba | Atascos que se resuelven solos | Bloqueos (hay que abrir) | Puentes en la tolva | Recargas de tolva | Vaciados de cajón |
|---|---|---|---|---|---|
| Tradicional con palo | 44 | 2.2 | 1 | 196 | 345 |
| Despalada (sin palo) | 0 | 0.0 | 1 | 178 | 345 |
| Suave / bajo polvo | 113 | 5.8 | 0 | 210 | 345 |
| Compuesta con hierbas | 121 | 6.0 | 2 | 217 | 345 |
| Barbacuá / estacionada | 161 | 8.0 | 1 | 202 | 345 |
| Para tereré (gruesa) | 237 | 11.8 | 0 | 226 | 345 |
| Orgánica hoja gruesa | 85 | 4.4 | 0 | 235 | 345 |
| Uruguaya (fina, sin palo) | 0 | 0.0 | 10 | 154 | 345 |
| Chimarrão (brasileña) | 0 | 0.0 | 25 | 140 | 345 |

En un año son **1095 ciclos**, **33 kg** de yerba, **2.5 cargas** de batería y solo **9 horas** de motor (los motores de este tipo duran cientos de horas).

## 7. ¿Qué cambia más la precisión de la dosis?

Variación de referencia (yerba tradicional, 30 g): **5.7 %**.

| Si cambia… | CV mínimo | CV máximo |
|---|---|---|
| Palo: 0 % a 40 % | 4.7 % | 6.3 % |
| Palo más largo: 6 a 20 mm | 5.5 % | 5.7 % |
| Polvo: 5 % a 50 % | 5.7 % | 5.9 % |
| Densidad: 0,25 a 0,40 | 5.3 % | 6.3 % |
| Dosis: 15 g a 60 g | 4.7 % | 7.3 % |

**Lectura:** lo que más pesa es el **tamaño de la dosis** (menos vueltas = menos precisión) y la **cantidad de palo**. En ningún caso se pasa del 15 %.

## Qué cambia en el diseño con todo esto

| # | Hallazgo | Qué se hace |
|---|---|---|
| 1 | Los mates quedaban entre dos largos de paleta | **Cuatro largos: 50, 65, 80 y 100 mm** ✅ hecho |
| 2 | Las calabazas quedaban justo por debajo del 90 % en 15 s | **La limpieza normal pasa a 20 s** ✅ hecho |
| 2b | La yerba seca y el mate dulce necesitan más | **Limpieza larga de 40 s** manteniendo el botón 2 s ✅ hecho en el firmware |
| 3 | Cada mate necesita otra dosis (18 a 40 g) | **3 tamaños de dosis** (20, 30 y 40 g) que se eligen con doble toque ✅ hecho en el firmware |
| 4 | Las yerbas finas hacen puente en la tolva | Agitador en la tolva (pendiente de diseño) |
| 5 | El agua del mate lavado se junta en el cajón | Cajón estanco o con rejilla (pendiente de diseño) |
| 6 | Torpedo, uruguayo ancho y guampa no entran | Versión alta/ancha cambiando `H` y `nicho_ancho` (pendiente) |
| 7 | El eje del motor en el sinfín es el encastre más sensible | Imprimir primero una pieza de prueba |

![Limpieza por mate y estado](imagenes/sim_limpieza.png)

![Dosificación por yerba](imagenes/sim_yerbas.png)
