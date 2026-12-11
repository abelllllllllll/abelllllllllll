"""Genera la plantilla gratuita Caja Clara Lite (Excel, compatible con Google Sheets).

Uso: python3 build_lite.py [salida.xlsx] [--demo]
--demo rellena datos ficticios (solo para probar fórmulas, no para entregar).
"""
import sys
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "Caja-Clara-Lite.xlsx"
DEMO = "--demo" in sys.argv
ROWS = 300
PRO_URL = "https://messirvemix.myshopify.com/products/caja-clara-pro-control-financiero-para-autonomos-excel-y-google-sheets"

AZUL = "1F3A5F"
CLARO = "EAF1F8"
H = Font(bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor=AZUL)
INFILL = PatternFill("solid", fgColor="FFF9E6")
CALCFILL = PatternFill("solid", fgColor=CLARO)
THIN = Border(bottom=Side(style="thin", color="D0D7E2"))
EUR = '#,##0.00 €'
PCT = '0%'

wb = Workbook()

# ---------- Léeme ----------
ws = wb.active
ws.title = "Léeme"
ws.column_dimensions["A"].width = 100
lines = [
    ("Caja Clara Lite — control de ingresos, gastos e impuestos para autónomos", Font(bold=True, size=16, color=AZUL)),
    ("Plantilla gratuita. Funciona en Excel (2010 o posterior) y en Google Sheets. Sin macros.", None),
    ("", None),
    ("Cómo usarla (5 minutos a la semana)", Font(bold=True, size=12)),
    ("1. En Config, pon el año y revisa los porcentajes (celdas amarillas).", None),
    ("2. En Ingresos, apunta cada factura que emites: fecha, número, cliente, base, IVA y retención si la hay.", None),
    ("3. En Gastos, apunta cada gasto de la actividad y marca si es deducible.", None),
    ("4. En Resumen verás cada mes y cada trimestre: beneficio, IVA y una reserva orientativa de IRPF.", None),
    ("Solo escribe en las celdas amarillas. Las azules se calculan solas.", Font(italic=True)),
    ("", None),
    ("Importante", Font(bold=True, size=12)),
    ("Es una herramienta de organización. Los cálculos de impuestos son orientativos y simplificados:", None),
    ("no son una liquidación oficial ni asesoramiento fiscal, y no presentan modelos. Confirma los tipos con tu gestor.", None),
    ("", None),
    ("¿Quieres más?", Font(bold=True, size=12)),
    ("Caja Clara Pro añade: dashboard con 16 indicadores y 5 gráficos, estado automático de cada factura", None),
    ("(cobrada, parcial, pendiente o vencida), registro de clientes, flujo de caja, objetivos y categorías de gasto.", None),
    ("Versión Pro y versiones por sector: " + PRO_URL, Font(color="0563C1", underline="single")),
    ("", None),
    ("© Caja Clara. Licencia gratuita de uso para tu negocio. No se permite revenderla.", Font(size=9, color="777777")),
]
for i, (txt, font) in enumerate(lines, start=1):
    c = ws.cell(row=i, column=1, value=txt)
    if font:
        c.font = font
    c.alignment = Alignment(wrap_text=True)
ws.cell(row=18, column=1).hyperlink = PRO_URL

# ---------- Config ----------
cf = wb.create_sheet("Config")
cf.column_dimensions["A"].width = 42
cf.column_dimensions["B"].width = 16
cf.column_dimensions["C"].width = 60
cfg = [
    ("Año", 2027, None, "El año que vas a controlar."),
    ("IVA general", 0.21, PCT, "Tipo de IVA que aplicas normalmente. Puedes cambiarlo en cada factura."),
    ("Reserva IRPF sobre el beneficio", 0.20, PCT, "Orientativo. En el modelo 130 se adelanta el 20 % del rendimiento neto."),
    ("Retención IRPF habitual en tus facturas", 0, PCT, "0 % si no te retienen. Profesionales: 15 % (7 % al empezar). Confírmalo."),
]
cf["A1"], cf["B1"], cf["C1"] = "Ajuste", "Valor", "Nota"
for c in cf[1]:
    c.font, c.fill = H, HFILL
for r, (k, v, fmt, note) in enumerate(cfg, start=2):
    cf.cell(row=r, column=1, value=k)
    cell = cf.cell(row=r, column=2, value=v)
    cell.fill = INFILL
    if fmt:
        cell.number_format = fmt
    cf.cell(row=r, column=3, value=note).alignment = Alignment(wrap_text=True)
ANIO, IVA, IRPF, RET = "Config!$B$2", "Config!$B$3", "Config!$B$4", "Config!$B$5"


def header(sheet, cols):
    for i, (name, width) in enumerate(cols, start=1):
        c = sheet.cell(row=1, column=i, value=name)
        c.font, c.fill = H, HFILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        sheet.column_dimensions[c.column_letter].width = width
    sheet.row_dimensions[1].height = 32
    sheet.freeze_panes = "A2"


# ---------- Ingresos ----------
ing = wb.create_sheet("Ingresos")
header(ing, [("Fecha", 12), ("Nº factura", 12), ("Cliente", 28), ("Base (sin IVA)", 15), ("IVA %", 8),
             ("Cuota IVA", 13), ("Retención IRPF %", 11), ("Retención", 12), ("Total factura", 15)])
for r in range(2, ROWS + 2):
    for col, fmt in (("A", "dd/mm/yyyy"), ("B", None), ("C", None), ("D", EUR), ("E", PCT), ("G", PCT)):
        c = ing[f"{col}{r}"]
        c.fill = INFILL
        if fmt:
            c.number_format = fmt
    ing[f"F{r}"] = f'=IF(D{r}="","",D{r}*IF(E{r}="",{IVA},E{r}))'
    ing[f"H{r}"] = f'=IF(D{r}="","",D{r}*IF(G{r}="",{RET},G{r}))'
    ing[f"I{r}"] = f'=IF(D{r}="","",D{r}+F{r}-H{r})'
    for col in "FHI":
        ing[f"{col}{r}"].fill, ing[f"{col}{r}"].number_format = CALCFILL, EUR

# ---------- Gastos ----------
gas = wb.create_sheet("Gastos")
header(gas, [("Fecha", 12), ("Proveedor", 24), ("Concepto", 30), ("Base (sin IVA)", 15), ("IVA %", 8),
             ("Cuota IVA", 13), ("¿Deducible?", 11), ("Total", 14)])
dv = DataValidation(type="list", formula1='"Sí,No"', allow_blank=True)
gas.add_data_validation(dv)
dv.add(f"G2:G{ROWS + 1}")
for r in range(2, ROWS + 2):
    for col, fmt in (("A", "dd/mm/yyyy"), ("B", None), ("C", None), ("D", EUR), ("E", PCT), ("G", None)):
        c = gas[f"{col}{r}"]
        c.fill = INFILL
        if fmt:
            c.number_format = fmt
    gas[f"F{r}"] = f'=IF(D{r}="","",D{r}*IF(E{r}="",{IVA},E{r}))'
    gas[f"H{r}"] = f'=IF(D{r}="","",D{r}+F{r})'
    for col in "FH":
        gas[f"{col}{r}"].fill, gas[f"{col}{r}"].number_format = CALCFILL, EUR

# ---------- Resumen ----------
res = wb.create_sheet("Resumen", 1)
header(res, [("Mes", 14), ("Ingresos (base)", 15), ("Gastos deducibles (base)", 15), ("Beneficio", 14),
             ("IVA cobrado", 13), ("IVA deducible", 13), ("Apartar IVA", 13), ("Retenciones", 13),
             ("Apartar IRPF (orientativo)", 15), ("Total a apartar", 15)])
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto",
         "Septiembre", "Octubre", "Noviembre", "Diciembre"]
IR, GR = f"$2:${ROWS + 1}", None
iA, iD, iF, iH = (f"Ingresos!${c}$2:${c}${ROWS + 1}" for c in "ADFH")
gA, gD, gF, gG = (f"Gastos!${c}$2:${c}${ROWS + 1}" for c in "ADFG")
for m in range(1, 13):
    r = m + 1
    ini, fin = f"DATE({ANIO},{m},1)", f"DATE({ANIO},{m + 1},1)"
    rng_i = f'{iA},">="&{ini},{iA},"<"&{fin}'
    rng_g = f'{gA},">="&{ini},{gA},"<"&{fin},{gG},"Sí"'
    res[f"A{r}"] = MESES[m - 1]
    res[f"B{r}"] = f"=SUMIFS({iD},{rng_i})"
    res[f"C{r}"] = f"=SUMIFS({gD},{rng_g})"
    res[f"D{r}"] = f"=B{r}-C{r}"
    res[f"E{r}"] = f"=SUMIFS({iF},{rng_i})"
    res[f"F{r}"] = f"=SUMIFS({gF},{rng_g})"
    res[f"G{r}"] = f"=MAX(0,E{r}-F{r})"
    res[f"H{r}"] = f"=SUMIFS({iH},{rng_i})"
    res[f"I{r}"] = f"=MAX(0,D{r}*{IRPF}-H{r})"
    res[f"J{r}"] = f"=G{r}+I{r}"
# trimestres y total
start = 15
res.cell(row=start - 1, column=1, value="Por trimestre").font = Font(bold=True, color=AZUL)
for q in range(4):
    r = start + q
    a, b = 2 + q * 3, 4 + q * 3
    res[f"A{r}"] = f"{q + 1}.º trimestre"
    for col in "BCDEFH":
        res[f"{col}{r}"] = f"=SUM({col}{a}:{col}{b})"
    res[f"G{r}"] = f"=MAX(0,E{r}-F{r})"
    res[f"I{r}"] = f"=MAX(0,D{r}*{IRPF}-H{r})"
    res[f"J{r}"] = f"=G{r}+I{r}"
tot = start + 4
res[f"A{tot}"] = "Total año"
for col in "BCDEFGHIJ":
    res[f"{col}{tot}"] = f"=SUM({col}2:{col}13)"
for row in res.iter_rows(min_row=2, max_row=tot, min_col=2, max_col=10):
    for c in row:
        if c.value is not None:
            c.number_format = EUR
            c.fill = CALCFILL
            c.border = THIN
for c in res[tot]:
    c.font = Font(bold=True)
note = tot + 2
res[f"A{note}"] = ("Apartar IVA = IVA cobrado − IVA deducible del periodo. Apartar IRPF = beneficio × % de Config "
                   "− retenciones. Ambos orientativos: confirma con tu gestor.")
res[f"A{note}"].font = Font(italic=True, size=9, color="555555")
res.merge_cells(f"A{note}:J{note}")
res[f"A{note}"].alignment = Alignment(wrap_text=True)
res.row_dimensions[note].height = 30

if DEMO:
    y = cfg[0][1]
    for r, (d, n, cl, base, ret) in enumerate([(date(y, 1, 10), "2026-001", "Cliente A", 1000, 0.15),
                                               (date(y, 2, 3), "2026-002", "Cliente B", 500, None),
                                               (date(y, 4, 20), "2026-003", "Cliente C", 2000, None)], start=2):
        ing[f"A{r}"], ing[f"B{r}"], ing[f"C{r}"], ing[f"D{r}"] = d, n, cl, base
        if ret is not None:
            ing[f"G{r}"] = ret
    for r, (d, p, base, ded) in enumerate([(date(y, 1, 15), "Gestoría", 100, "Sí"),
                                           (date(y, 1, 20), "Comida", 30, "No"),
                                           (date(y, 4, 2), "Software", 50, "Sí")], start=2):
        gas[f"A{r}"], gas[f"B{r}"], gas[f"C{r}"], gas[f"D{r}"], gas[f"G{r}"] = d, p, "Prueba", base, ded

wb.save(OUT)
print("Escrito", OUT)
