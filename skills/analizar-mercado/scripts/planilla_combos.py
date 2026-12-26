"""Planilla para saber si un combo deja plata.
   python planilla_combos.py combos.json salida.xlsx
JSON: {"negocio": "...", "productos": [{"cod","nombre","venta"?,"nota"?,"ref"?}], "combos": [{"id","nombre","desc", "items": [[cod, cantidad], ...], "precio"?, "ref"?, "nota"?}]}
   costo = sin IVA; venta, precio (del combo) y ref (lo mismo en la competencia) = con IVA.
Costos y precios que falten quedan en amarillo; la hoja Resultado avisa qué falta en vez de mostrar una ganancia falsa."""
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L

D = json.load(open(sys.argv[1], encoding='utf-8')); W = Workbook()
AM, NE, GR = (PatternFill('solid', fgColor=c) for c in ('FFF2B3', '0B0B0B', 'F3F1EC'))
linea = Border(bottom=Side(style='thin', color='D9D5CC')); PESOS, PCT = '"$" #,##0', '0.0%'
def cab(h, fila, T, anchos):
    for i, (t, a) in enumerate(zip(T, anchos), 1):
        c = h.cell(fila, i, t); c.font = Font(bold=True, color='FFFFFF'); c.fill = NE
        c.alignment = Alignment(wrap_text=True, vertical='center'); h.column_dimensions[L(i)].width = a
    h.row_dimensions[fila].height = 64; h.freeze_panes = h.cell(fila+1, 1)

p = W.active; p.title = 'Precios'
p['A1'] = 'Completá lo amarillo: costo SIN IVA y precio de venta CON IVA'; p['A1'].font = Font(bold=True, size=13)
p['A2'] = 'IVA'; p['B2'] = .21; p['C2'] = 'Otros gastos sobre la venta (Ingresos Brutos, comisión de tarjeta). Preguntale al contador'; p['D2'] = 0
for c in ('B2', 'D2'): p[c].number_format = PCT; p[c].fill = AM
cab(p, 4, ['Código', 'Producto', 'Costo sin IVA', 'Precio de venta con IVA', 'Stock', 'Precio de referencia en el mercado', 'Nota'], [12, 46, 16, 18, 10, 38, 52])
P0 = 5
for i, x in enumerate(D['productos']):
    f = P0+i
    for j, v in enumerate([x['cod'], x['nombre'], x.get('costo'), x.get('venta'), x.get('stock'), x.get('ref', ''), x.get('nota', '')], 1):
        c = p.cell(f, j, v); c.border = linea; c.alignment = Alignment(wrap_text=True, vertical='top')
        if j in (3, 4, 5): c.fill = AM
        if j in (3, 4): c.number_format = PESOS
P1 = P0+len(D['productos'])-1; cods = {x['cod']: P0+i for i, x in enumerate(D['productos'])}

d = W.create_sheet('Detalle'); cab(d, 1, ['Combo', 'Código', 'Producto', 'Cantidad', 'Venta suelta', 'Costo sin IVA', 'Falta dato', 'Falta costo'], [9, 12, 46, 11, 16, 16, 12, 12]); f = 2; rango = {}
for k in D['combos']:
    a = f
    for cod, n in k['items']:
        if cod not in cods: sys.exit(f"{k['id']}: el producto {cod} no está en la lista")
        q = cods[cod]
        for j, v in enumerate([k['id'], cod, f'=Precios!B{q}', n, f'=D{f}*Precios!D{q}', f'=D{f}*Precios!C{q}', f'=IF(OR(Precios!C{q}="",Precios!D{q}=""),1,0)', f'=IF(Precios!C{q}="",1,0)'], 1):
            c = d.cell(f, j, v); c.border = linea
            if j == 4: c.fill = AM
            if j in (5, 6): c.number_format = PESOS
        f += 1
    rango[k['id']] = (a, f-1)

r = W.create_sheet('Resultado', 0)
r['A1'] = f"Combos de {D['negocio']}: ¿dejan plata?"; r['A1'].font = Font(bold=True, size=14)
r['A2'] = 'Cambiá el descuento (amarillo) y mirá la ganancia. Los costos y precios se cargan en la hoja Precios.'
cab(r, 4, ['Combo', 'Nombre', 'Comprado suelto', 'Descuento', 'Precio del combo', 'Costo sin IVA', 'Ganancia por combo', 'Margen sobre la venta neta', 'Ganancia sin descuento', 'Cuánto más hay que vender para ganar lo mismo', 'Precio mínimo sin perder', '¿Sirve?'], [9, 34, 15, 12, 15, 14, 15, 14, 15, 20, 15, 24])
for i, k in enumerate(D['combos']):
    f = 5+i; a, b = rango[k['id']]; ok = f'SUM(Detalle!G{a}:G{b})=0'; iva, ot = 'Precios!$B$2', 'Precios!$D$2'; s = lambda x: f'=IF({ok},{x},"")'
    V = [k['id'], k['nombre'], s(f'SUM(Detalle!E{a}:E{b})'), k.get('desc', .05), s(f'C{f}*(1-D{f})'), s(f'SUM(Detalle!F{a}:F{b})'),
         s(f'E{f}/(1+{iva})*(1-{ot})-F{f}'), s(f'G{f}/(E{f}/(1+{iva}))'), s(f'C{f}/(1+{iva})*(1-{ot})-F{f}'),
         s(f'IF(G{f}<=0,"No se recupera",I{f}/G{f}-1)'), s(f'F{f}/(1-{ot})*(1+{iva})'),
         f'=IF({ok},IF(G{f}<=0,"NO, perdés plata",IF(H{f}<0.1,"Justo, margen bajo","Sí")),"Faltan datos: "&SUM(Detalle!G{a}:G{b}))']
    for j, v in enumerate(V, 1):
        c = r.cell(f, j, v); c.border = linea; c.alignment = Alignment(wrap_text=True, vertical='center')
        c.number_format = PCT if j in (4, 8, 10) else PESOS if j in (3, 5, 6, 7, 9, 11) else 'General'
        if j == 4: c.fill = AM
        if j == 12: c.font = Font(bold=True)
z = 4+len(D['combos'])
# ---- a cuánto vender cada combo: solo hace falta el costo
v = W.create_sheet('Precio del combo', 1)
v['A1'] = '¿A cuánto se puede vender cada combo?'; v['A1'].font = Font(bold=True, size=14)
v['A2'] = 'Solo necesita los costos. Escribí tu precio en lo amarillo. Todos los precios son con IVA incluido.'
cab(v, 4, ['Combo', 'Nombre', 'Qué lleva', 'Costo sin IVA', 'Precio mínimo sin perder', 'Precio con 15% de margen', 'Con 20%', 'Con 25%', 'Tu precio', 'Ganancia por combo', 'Margen', 'Lo mismo en la competencia', 'Diferencia con ellos', 'Nota'], [8, 26, 44, 13, 14, 14, 13, 13, 13, 13, 10, 16, 13, 60])
nom = {x['cod']: x['nombre'] for x in D['productos']}
for i, k in enumerate(D['combos']):
    f = 5+i; a, b = rango[k['id']]; hay = f'SUM(Detalle!H{a}:H{b})=0'; iva, ot = 'Precios!$B$2', 'Precios!$D$2'
    P = lambda m: f'=IF({hay},D{f}*(1+{iva})/(1-{ot}-{m}),"")'; con = f'AND({hay},I{f}<>"")'
    F = [k['id'], k['nombre'], ' + '.join(f'{n} {nom[q]}' for q, n in k['items']), f'=IF({hay},SUM(Detalle!F{a}:F{b}),"Falta costo")', P(0), P(.15), P(.2), P(.25), k.get('precio'),
         f'=IF({con},I{f}/(1+{iva})*(1-{ot})-D{f},"")', f'=IF({con},J{f}/(I{f}/(1+{iva})),"")', k.get('ref'), f'=IF(AND(I{f}<>"",L{f}<>""),I{f}/L{f}-1,"")', k.get('nota', '')]
    for j, x in enumerate(F, 1):
        q = v.cell(f, j, x); q.border = linea; q.alignment = Alignment(wrap_text=True, vertical='center'); q.number_format = PCT if j in (11, 13) else PESOS if 4 <= j <= 12 else 'General'
        if j == 9: q.fill = AM
v.conditional_formatting.add(f'J5:K{z}', FormulaRule(formula=['AND(ISNUMBER($J5),$J5<=0)'], fill=PatternFill('solid', bgColor='F6B8A6')))
v.conditional_formatting.add(f'J5:K{z}', FormulaRule(formula=['AND(ISNUMBER($J5),$J5>0)'], fill=PatternFill('solid', bgColor='BFE3C0')))
for t, col in (('NO', 'F6B8A6'), ('Sí', 'BFE3C0'), ('Ju', 'FFE08A'), ('Fa', 'E4E1DA')):
    r.conditional_formatting.add(f'L5:L{z}', FormulaRule(formula=[f'LEFT($L5,2)="{t}"'], fill=PatternFill('solid', bgColor=col)))
for h in W: h.sheet_view.showGridLines = False; h.page_setup.orientation = 'landscape'; h.page_setup.fitToWidth = 1; h.page_setup.fitToHeight = 0; h.sheet_properties.pageSetUpPr.fitToPage = True
W.save(sys.argv[2]); print('ok', sys.argv[2], len(D['productos']), 'productos', len(D['combos']), 'combos')
