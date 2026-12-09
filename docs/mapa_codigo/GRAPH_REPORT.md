# Mapa hecho a mano de `analisis_datos/`

> El grafo de la herramienta graphify está en `graphify-out/`. Este es el mapa anterior, hecho a mano.

Generado desde el código (AST de Python). Abre `graph.html` en el navegador para el mapa interactivo; los datos crudos están en `graph.json`.

**Cifras:** 9 archivos .py · 667 líneas · 29 funciones · 31 llamadas internas · 13 ajustes en `config.py` · 19 lecturas de ajustes.

## Flujo

```
analizar.main → buscar_archivos → analizar_archivo
analizar_archivo → cargar → limpiar → resumir → graficar → escribir_reporte
crear_datos_ejemplo.main → crear_filas → datos/ventas_ejemplo.csv
```

## Hallazgos

1. **El flujo es una línea recta.** `analizar_archivo()` llama a los cinco pasos en orden; ninguna herramienta llama a otra.
2. **Un cruce entre módulos (a revisar):** `reporte.py` importa `_n()` de `resumir.py`. Es "privada" por el guion bajo, pero la usan dos archivos. Conviene moverla a un archivo común (p. ej. `herramientas/formato.py`) o renombrarla sin guion bajo.
3. **Acoplamiento por clave de diccionario:** `graficar()` recibe `resumen["tipos"]`, calculado por `tipos_de_columnas()` en el paso 3. Renombrar esa clave rompe el paso 4.
4. **Función más llamada:** `graficar._guardar()` (4 llamadas).
5. **Nada sobra:** todas las funciones tienen quien las llame y todos los ajustes de config se leen. `cargar.py` es el único paso que no lee ningún ajuste.
6. **Ajustes con más alcance:** `CARPETA_DATOS`, `COLOR_PRINCIPAL` y `MAX_GRAFICAS_POR_TIPO` (3 funciones cada uno).
