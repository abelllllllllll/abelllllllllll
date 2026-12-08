# Firmware del equipo v1

[`dispositivo_mate/dispositivo_mate.ino`](dispositivo_mate/dispositivo_mate.ino) — ESP32-C3 SuperMini.

## Instalar

1. Arduino IDE 2 → Gestor de placas → **esp32** de Espressif (versión 3.x).
2. Gestor de librerías → **Adafruit NeoPixel**.
3. Placa: **ESP32C3 Dev Module**, "USB CDC On Boot: Enabled".
4. Abrí el `.ino`, conectá por USB-C y subilo.

> **Estado:** se revisó que el código no tenga errores de sintaxis, pero **todavía no se compiló
> con el núcleo ESP32 real ni se probó en una placa**. Puede necesitar ajustes menores.

## Simulador

`simulador/` compila **este mismo firmware** en la computadora con motores, botón, tapa, tolva y batería
virtuales, y prueba **21 escenarios** (ciclo normal, tapa abierta, atascos, tolva vacía, batería baja, etc.).

```
python3 firmware/simulador/correr.py        # agrega --log para ver todo lo que imprime el equipo
```

Encontró y se corrigieron **4 errores**: el rotor trabado se daba por limpio, la tolva vacía se daba por
cargada, con batería justa se apagaba el driver del rotor, y la calibración no andaba desde "listo".

## Qué hace

- Máquina de estados: reposo → limpieza → esperar que des vuelta el mate → carga → listo.
- **Limpieza normal de 20 s** y **limpieza larga de 40 s** (mantener el botón 2 s).
- **Tres tamaños de dosis** (20, 30 y 40 g) que se cambian con doble toque; el anillo muestra 4, 8 o 12 luces.
- **Solo cargar**: un toque sin la tapa de limpieza puesta.
- **Seguridad**: no limpia con la tapa abierta y frena el rotor si se abre (además del corte por hardware).
- **Atascos**: si el sinfín deja de girar, retrocede media vuelta y reintenta 3 veces; si el rotor se frena, cambia de sentido.
- **Dosis por vueltas** (encoder), con antigoteo al final.
- **Batería**: no limpia por debajo de 7,1 V (para que el driver del rotor no se apague), no carga por debajo de 6,6 V y avisa por debajo de 7,3 V.
- **Tolva vacía**: sin yerba el sinfín gira más rápido; si pasa el 10 % de su velocidad con carga, frena y avisa.
- **Rotor bloqueado**: 3 tramos seguidos sin girar = error.
- **Sueño profundo** después de 2 minutos sin uso; el botón lo despierta.

## Valores a medir y ajustar

| Constante | Valor por defecto | Cómo medirla |
|---|---|---|
| `PULSOS_POR_VUELTA` | 7 × 298 | Pulsos del encoder × reducción del N20 que compres |
| `gramos_por_vuelta` | 1,46 | Calibración con balanza (mantener el botón 6 s) |
| `perfiles` | 20, 30, 40 g | `p=0..2` elige el tamaño y `d=<gramos>` lo cambia |
| `LIMPIEZA_TRAMO_MS`, `LIMPIEZA_TRAMOS` | 2,5 s × 8 | Según cuánto tarde en limpiar |
