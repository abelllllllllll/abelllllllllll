# Plan de fabricación del prototipo

La idea es **no imprimir todo de una**: cada etapa prueba un riesgo con pocas piezas y poca plata,
y recién si pasa se avanza a la siguiente. Así, si algo no funciona, se corrige el diseño antes de gastar
2,5 kg de plástico y 100 horas de impresora.

![Banco de prueba de la limpieza](../mecanica/imagenes/banco_limpieza.png)

## Calendario sugerido (con una impresora)

```mermaid
gantt
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    title Prototipo Mate Clean
    section Compras
    Lote A (motores, electrónica básica, filamento)  :a1, 2027-01-04, 10d
    Lote B (resto de la electrónica)                 :a2, after e1, 10d
    section Impresión y pruebas
    Etapa 0 · Pieza de prueba                        :e0, 2027-01-14, 1d
    Etapa 1 · Banco de limpieza                      :e1, after e0, 7d
    Etapa 2 · Banco del dosificador                  :e2, after e0, 7d
    Etapa 3 · Electrónica en la mesa                 :e3, after a2, 5d
    Etapa 4 · Equipo completo                        :e4, after e3, 14d
    Etapa 5 · Uso real (5 a 10 personas)             :e5, after e4, 14d
```

Son unas **9-10 semanas** de trabajo a ritmo tranquilo. Las fechas son un ejemplo.

## Resumen por etapa

| Etapa | Qué prueba | Plástico | Impresión | Compras | ¿Cuándo se pasa a la siguiente? |
|---|---|---|---|---|---|
| **0 · Pieza de prueba** | Que las holguras de tu impresora den bien | 14 g | 48 min | Filamento PETG | Los ejes y los insertos entran justo, sin juego |
| **1 · Banco de limpieza** | **El riesgo más grande**: que el rotor saque la yerba | 290 g | 15 h | Lote A | ≥ 90 % de yerba retirada en 20 s con mates de 3 materiales |
| **2 · Banco del dosificador** | Gramos por vuelta, precisión, atascos y puentes | 160 g | 8 h | Lote A | CV < 15 % en 10 cargas con 2 yerbas, sin bloqueos |
| **3 · Electrónica en la mesa** | Firmware real, sensores y batería | — | — | Lote B | Pasan los 21 casos del [simulador](../firmware/simulador/) en la placa real |
| **4 · Equipo completo** | Todo junto | 2,04 kg | 77 h | — | 50 ciclos seguidos sin error y desmontaje en < 60 s |
| **5 · Uso real** | Que a la gente le sirva | — | — | — | Lista de mejoras para la versión 2 |

Gramos y horas exactos de cada pieza: [docs/v1/impresion.md](../docs/v1/impresion.md) (laminado con PrusaSlicer).

## Compras

### Lote A · para las etapas 0, 1 y 2 (≈ 55-75 €)

| Qué | Para qué |
|---|---|
| 1 kg de **PETG** (cualquier color) | Bancos de prueba y piezas internas |
| 250 g de **TPU 95A** | Paletas |
| Motorreductor **JGA25-370, 6 V, ~130 rpm, con encoder** | Rotor |
| Motorreductor **N20, 6 V, ~100 rpm (1:298), con encoder** | Sinfín |
| **Fuente de 6 V y 2 A** (o un portapilas de 4 AA) + interruptor | Mover los motores sin electrónica |
| **Balanza de 0,1 g** | Medir dosis y limpieza |
| Kit de **tornillos M3** e **insertos** para calor | Armado |
| Motor vibrador moneda 3 V + diodo 1N5819 + resistencia 33 Ω | Prueba de puentes en la tolva |

### Lote B · para las etapas 3 y 4

El resto de la [lista de materiales](../docs/v1/lista_materiales.md): ESP32-C3, drivers, anillo LED, botón,
sensores, baterías, cargador, BMS, regulador, placa perforada y **1,5 kg más de PETG negro** para las carcasas.

## Etapa 0 · Pieza de prueba (1 día)

1. Imprimí `mecanica/stl_v1/pieza_prueba.stl` (**48 min**).
2. Probá en cada agujero: el **eje del N20** (fila de arriba), el **eje del JGA25** (fila del medio),
   un **inserto M3** con el soldador y un **tornillo M3**. Probá el taco de 10 × 10 en los 3 encastres.
3. Anotá cuál entra **justo, sin juego y sin forzar**.
4. Si no es el del medio, cambiá `holgura` (dispositivo_mate.scad) o los valores de `agujero_D` en `equipo_v1.scad`
   y volvé a exportar los STL. Si es el del medio, no cambies nada.

## Etapa 1 · Banco de limpieza (1 semana) — **la más importante**

**Piezas:** `banco_limpieza`, `columna_motor`, `asiento`, `cubo_rotor` y las paletas (empezá por la **mini** y la **larga**).

**Armado:** columna atornillada al centro de la base, motor adentro, cubo con 3 paletas, asiento apoyado en las 4 columnas.
El motor va directo a la fuente de 6 V con un interruptor; para invertir el giro, invertí los cables.

**Prueba (por cada mate):**
1. Pesá el **mate limpio y seco** → `peso_limpio_g`.
2. Cebá un mate normal, tomalo, sacá la bombilla y pesalo → `peso_antes_g`.
3. Ponelo boca abajo en el asiento y hacé **8 tramos de 2,5 s cambiando el sentido** (20 s).
4. Pesalo de nuevo → `peso_despues_g`. Anotá todo en [registro_pruebas.csv](registro_pruebas.csv).
5. Repetí con **al menos 3 materiales** (calabaza, vidrio o cerámica, y acero o silicona) y 2 estados (recién usado y reposado 2 h).
6. Corré `python calculos/analizar_pruebas.py`: da el % retirado de cada combinación.

**Si no llega al 90 %:**

| Lo que pasa | Qué cambiar |
|---|---|
| Las paletas no tocan la pared | Subir `paleta_alcance` (de 54 a 58) |
| El motor se frena | Bajar `paleta_esp` a 1,6 mm o usar TPU 85A |
| Queda yerba en el fondo | Paleta un largo más larga, si entra |
| La yerba queda pegada en la boca | Más tiempo: `LIMPIEZA_TRAMOS` de 8 a 10 |
| Nada alcanza | Replantear la limpieza **antes** de imprimir las carcasas |

## Etapa 2 · Banco del dosificador (1 semana, en paralelo)

**Piezas:** las 4 de `mecanica/stl/` (tolva de prueba, sinfín, soporte del N20 y base). Guía completa:
[fase2_banco_dosificador.md](../docs/fase2_banco_dosificador.md).

**Prueba:** 10 cargas de 30 g (unas 20,5 vueltas) con **2 o 3 yerbas** (una con palo y una fina).
Anotá los gramos en el registro y corré el analizador: te da el **CV** y el valor exacto de `g=` para el firmware.
Con la yerba fina, probá con y sin el **motor vibrador** pegado a la tolva.

## Etapa 3 · Electrónica en la mesa (1 semana)

1. Armá la placa en el perforado siguiendo [conexiones.md](../docs/v1/conexiones.md).
2. Antes de conectar nada: regulador a **5,0 V** y prueba de cortos.
3. Cargá el [firmware](../firmware/dispositivo_mate/dispositivo_mate.ino) y conectá los motores de los bancos.
4. Probá a mano los mismos casos del simulador:

| Caso | Qué hacer | Qué tiene que pasar |
|---|---|---|
| Ciclo normal | Tapa puesta (imán cerca del sensor), toque | 20 s de rotor, luz azul latiendo, toque, carga, luz verde |
| Tapa abierta | Sacar el imán mientras gira | El rotor para al instante (también por el microinterruptor) |
| Rotor trabado | Frenar el rotor con la mano | Cambia de sentido; si sigue trabado, luz roja |
| Sinfín trabado | Frenar el sinfín un segundo | Retrocede y termina la dosis |
| Tolva vacía | Cargar sin yerba | Para y avisa en naranja |
| Batería baja | Fuente de laboratorio a 7,0 V | No limpia; a 6,5 V no carga |
| Calibración | Mantener 6 s | Gira 20 vueltas |
| Dosis | Doble toque | Cambia entre 4, 8 y 12 luces |

## Etapa 4 · Equipo completo (2 semanas)

1. Imprimí el resto (77 h en total; las carcasas son lo más largo, ~20 h cada una: dejalas de noche).
2. Armado: [montaje.md](../docs/v1/montaje.md). Reusá columna, asiento, cubo y paletas de la etapa 1.
3. **Pruebas de integración:**

| Prueba | Meta |
|---|---|
| 50 ciclos seguidos | Sin errores; anotá atascos |
| Batería | ≥ 20 ciclos por carga (la simulación da ~300) |
| Ruido | Medir con una app de celular a 1 m (anotar) |
| Desmontaje para lavar (tapa, cajón, rejilla, tolva, plato, paletas) | < 60 s |
| Vuelco | Apoyado sobre un libro de 4 cm de un lado (≈ 10°) no se cae |
| Agua | 10 mates lavados seguidos: no llega agua a la torre de electrónica |

## Etapa 5 · Uso real (2 semanas)

Prestáselo a 5-10 personas. Preguntá: ¿lo usaste todos los días?, ¿qué te molestó?, ¿qué mate y qué yerba usás?,
¿cuánto pagarías? Con eso se arma la lista de la **versión 2**.

## Seguridad al fabricar

- **Baterías 18650:** usá celdas protegidas, cargalas con el cargador del equipo y nunca las dejes cargando sin mirar las primeras veces.
- **Soldador e insertos:** ventilá el lugar; el PETG caliente no es tóxico pero el humo molesta.
- **Motor del rotor:** con la tapa abierta no gira, pero en los bancos de prueba **no hay protección**: no metas los dedos con la fuente conectada.
- **Contacto con alimentos:** las piezas impresas son para probar, no para uso diario. Lavalas y no dejes yerba húmeda días adentro.
