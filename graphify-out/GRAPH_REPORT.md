# Graph Report - abelllllllllll  (2026-12-09)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 79 nodes · 144 edges · 8 communities (4 shown, 4 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6ee38935`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Paso 3: Resumir (estadísticas y hallazgos)
- Paso 4: Graficar
- Entrada: analizar.py
- Paso 1: Cargar
- Paso 2: Limpiar
- Paso 5: Reporte
- Config y datos de ejemplo

## God Nodes (most connected - your core abstractions)
1. `resumir()` - 12 edges
2. `graficar()` - 10 edges
3. `analizar_archivo()` - 9 edges
4. `cargar()` - 8 edges
5. `_guardar()` - 7 edges
6. `_cargar_csv()` - 6 edges
7. `escribir_reporte()` - 6 edges
8. `_n()` - 6 edges
9. `_intentar_convertir()` - 6 edges
10. `limpiar()` - 6 edges

## Surprising Connections (you probably didn't know these)
- `analizar_archivo()` --calls--> `cargar()`  [EXTRACTED]
  analisis_datos/analizar.py → analisis_datos/herramientas/cargar.py
- `analizar_archivo()` --calls--> `graficar()`  [EXTRACTED]
  analisis_datos/analizar.py → analisis_datos/herramientas/graficar.py
- `analizar_archivo()` --calls--> `limpiar()`  [EXTRACTED]
  analisis_datos/analizar.py → analisis_datos/herramientas/limpiar.py
- `analizar_archivo()` --calls--> `escribir_reporte()`  [EXTRACTED]
  analisis_datos/analizar.py → analisis_datos/herramientas/reporte.py
- `analizar_archivo()` --calls--> `resumir()`  [EXTRACTED]
  analisis_datos/analizar.py → analisis_datos/herramientas/resumir.py

## Import Cycles
- None detected.

## Communities (8 total, 4 thin omitted)

### Community 0 - "Paso 3: Resumir (estadísticas y hallazgos)"
Cohesion: 0.19
Nodes (9): _celdas_vacias(), _correlaciones(), _hallazgos(), _n(), _resumen_fechas(), _resumen_numeros(), _resumen_textos(), resumir() (+1 more)

### Community 1 - "Paso 4: Graficar"
Cohesion: 0.23
Nodes (8): barras(), graficar(), _guardar(), histogramas(), linea_de_tiempo(), mapa_correlacion(), _nombre_seguro(), _se_promedia()

### Community 2 - "Entrada: analizar.py"
Cohesion: 0.31
Nodes (3): analizar_archivo(), buscar_archivos(), main()

### Community 5 - "Paso 5: Reporte"
Cohesion: 0.32
Nodes (3): escribir_reporte(), _lista(), _tabla_markdown()

## Knowledge Gaps
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `resumir()` connect `Paso 3: Resumir (estadísticas y hallazgos)` to `Entrada: analizar.py`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._
- **Why does `graficar()` connect `Paso 4: Graficar` to `Entrada: analizar.py`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Why does `analizar_archivo()` connect `Entrada: analizar.py` to `Paso 3: Resumir (estadísticas y hallazgos)`, `Paso 4: Graficar`, `Paso 1: Cargar`, `Paso 2: Limpiar`, `Paso 5: Reporte`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._