# Genera las evidencias A1.4, A2.4 y A3.3 (xlsx) a partir de las tablas marcadas con
# <!-- tabla:ID --> en el documento Markdown, que es la única fuente del contenido.
# Las columnas calculadas usan fórmulas. Sus valores se calculan con pycel y se guardan
# como valores en caché para que cualquier visor los muestre; Excel recalcula al abrir.
# Uso: python generar_evidencias.py <documento.md> <carpeta_evidencias>
import html
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from pycel import ExcelCompiler

MD, OUT = sys.argv[1], sys.argv[2]
FECHA = "18 de diciembre de 2026"
CASO = "Gobernación de Napo (caso de estudio institucional)"
ASIG = "Seguridad Informática (UEA-L-UFPTI-015), Guía de Prácticas #01, Entrega 01"
FUENTE_MD = "herramientas/desarrollo-secciones-1-3.md"
FILAS_MATRIZ = 64  # filas 5 a 64: 60 riesgos posibles en la matriz única del proyecto

# ---------- lectura del Markdown ----------

def limpiar(s):
    return s.replace("**", "").replace("`", "").strip()


def leer_tablas(path):
    lineas = open(path, encoding="utf-8").read().splitlines()
    tablas, i = {}, 0
    while i < len(lineas):
        m = re.fullmatch(r"<!-- tabla:(\S+) -->", lineas[i].strip())
        if not m:
            i += 1
            continue
        j, filas = i + 1, []
        while j < len(lineas) and lineas[j].startswith("|"):
            filas.append([limpiar(c) for c in lineas[j].strip().strip("|").split("|")])
            j += 1
        tablas[m.group(1)] = (filas[0], filas[2:])
        i = j
    return tablas


def leer_referencias(path):
    sec = open(path, encoding="utf-8").read().split("## Referencias", 1)[1]
    return [l.strip().replace("*", "") for l in sec.splitlines() if l.strip()]


PREFIJOS = {
    "GPN, s. f.-a": "Gobernación de la Provincia de Napo. (s. f.-a)",
    "GPN, 2026a": "Gobernación de la Provincia de Napo. (2026a)",
    "GPN, 2026c": "Gobernación de la Provincia de Napo. (2026c)",
    "GPN, 2026d": "Gobernación de la Provincia de Napo. (2026d)",
    "ISO/IEC 27002:2022": "International Organization for Standardization & International Electrotechnical Commission. (2022b)",
    "ISO/IEC 27005:2022": "International Organization for Standardization & International Electrotechnical Commission. (2022a)",
    "CIS, 2021": "Center for Internet Security. (2021)",
    "CIS, s. f.": "Center for Internet Security. (s. f.)",
    "NIST, 2024": "National Institute of Standards and Technology. (2024)",
}


def referencias(citas, refs):
    return [next(r for r in refs if r.startswith(PREFIJOS[c])) for c in citas]

# ---------- estilos ----------

AR = "Arial"
F_TIT = Font(name=AR, size=13, bold=True, color="1F3864")
F_NOTA = Font(name=AR, size=9, italic=True, color="595959")
F_HDR = Font(name=AR, size=10, bold=True, color="FFFFFF")
F_TXT = Font(name=AR, size=10)
F_NEG = Font(name=AR, size=10, bold=True)
F_IN = Font(name=AR, size=10, color="0000FF")      # valoración editable
F_LINK = Font(name=AR, size=10, color="008000")    # dato vinculado desde otra hoja
R_HDR = PatternFill("solid", fgColor="1F4E78")
LINEA = Side(style="thin", color="BFBFBF")
BORDE = Border(left=LINEA, right=LINEA, top=LINEA, bottom=LINEA)
ARRIBA = Alignment(vertical="top", wrap_text=True)
CENTRO = Alignment(horizontal="center", vertical="center", wrap_text=True)
# Convención de semáforo de la matriz de riesgos; cada celda lleva además el texto del nivel.
COLOR = {"Crítico": "FF7C80", "Alto": "F4B183", "Medio": "FFE699", "Bajo": "A9D08E"}


def solido(c):
    return PatternFill(start_color=c, end_color=c, fill_type="solid")


def titulo(ws, texto, nota, ultima_col, alto_nota=42):
    ws["A1"] = texto
    ws["A1"].font = F_TIT
    if nota:
        ws["A2"] = nota
        ws["A2"].font = F_NOTA
        ws["A2"].alignment = ARRIBA
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ultima_col)
        ws.row_dimensions[2].height = alto_nota


def encabezado(ws, fila, titulos, anchos=None, col0=1):
    for k, t in enumerate(titulos):
        c = ws.cell(fila, col0 + k, t)
        c.font, c.fill, c.alignment, c.border = F_HDR, R_HDR, CENTRO, BORDE
        if anchos:
            ws.column_dimensions[get_column_letter(col0 + k)].width = anchos[k]
    ws.row_dimensions[fila].height = 32


def celda(ws, f, c, v, fuente=F_TXT, alin=ARRIBA):
    x = ws.cell(f, c, v)
    x.font, x.alignment, x.border = fuente, alin, BORDE
    return x


def hoja_notas(wb, contenido, citas, t, refs):
    ws = wb.create_sheet("Notas")
    titulo(ws, "Notas y convenciones", None, 2)
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 112
    filas = [
        ("Caso de estudio", CASO),
        ("Asignatura", ASIG),
        ("Contenido", contenido),
        ("Fuente del contenido", f"{FUENTE_MD} (las tablas de este libro se generan a partir de ese documento)"),
        ("Fecha", FECHA),
        ("Procedencia de los datos", "05_registro_procedencia_datos.md (misma carpeta): fuente de cada dato público "
                                     "y razón de plausibilidad de cada dato generado."),
        ("Alcance", "Réplica simulada con fines académicos: los componentes técnicos son ficticios 🟣. "
                    "No se realizaron pruebas sobre sistemas reales ni se incluyen credenciales, "
                    "datos personales o información reservada."),
    ]
    r = 3
    for k, v in filas:
        celda(ws, r, 1, k, F_NEG)
        celda(ws, r, 2, v)
        r += 1
    r += 1
    enc, etiquetas = t["etiquetas"]
    encabezado(ws, r, enc)
    for et, sig in etiquetas:
        r += 1
        celda(ws, r, 1, et, F_NEG)
        celda(ws, r, 2, sig)
    r += 2
    encabezado(ws, r, ["Convención de celdas", "Significado"])
    for k, v in [("Texto azul", "Valoración editable del analista ⚪."),
                 ("Texto verde", "Dato vinculado desde otra hoja mediante fórmula."),
                 ("Columnas calculadas", "Fórmulas: se recalculan al cambiar las valoraciones; no se editan a mano.")]:
        r += 1
        celda(ws, r, 1, k, F_NEG)
        celda(ws, r, 2, v)
    r += 2
    encabezado(ws, r, ["Referencias (APA 7)", ""])
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    for ref in referencias(citas, refs):
        r += 1
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        celda(ws, r, 1, ref)
        ws.row_dimensions[r].height = 28

# ---------- cálculo de fórmulas y valores en caché ----------

def calcular(ruta):
    """Evalúa cada fórmula con pycel. Devuelve {hoja: {celda: valor}}."""
    xl = ExcelCompiler(filename=ruta)
    wbf = load_workbook(ruta)
    valores = {}
    for ws in wbf.worksheets:
        for fila in ws.iter_rows():
            for c in fila:
                if isinstance(c.value, str) and c.value.startswith("="):
                    v = xl.evaluate(f"'{ws.title}'!{c.coordinate}")
                    if isinstance(v, float) and v.is_integer():
                        v = int(v)
                    valores.setdefault(ws.title, {})[c.coordinate] = v
    return valores


def inyectar(ruta, valores):
    """Escribe los valores calculados como caché <v> de cada fórmula en el XML de las hojas."""
    with zipfile.ZipFile(ruta) as z:
        infos = z.infolist()
        contenido = {i.filename: z.read(i.filename) for i in infos}
    wbxml = contenido["xl/workbook.xml"].decode("utf-8")
    rels = contenido["xl/_rels/workbook.xml.rels"].decode("utf-8")
    hojas = {}
    for tag in re.findall(r"<sheet\b[^>]*/>", wbxml):
        nombre = html.unescape(re.search(r'name="([^"]*)"', tag).group(1))
        rid = re.search(r'r:id="([^"]*)"', tag).group(1)
        rel = re.search(rf'<Relationship\b[^>]*Id="{rid}"[^>]*/>', rels).group(0)
        destino = re.search(r'Target="([^"]*)"', rel).group(1).lstrip("/")
        hojas[nombre] = destino if destino.startswith("xl/") else "xl/" + destino
    patron = re.compile(r'<c r="([A-Z]+[0-9]+)"([^>]*)><f>(.*?)</f>(?:<v\s*/>|<v></v>)?</c>', re.S)
    total = 0
    for nombre, vals in valores.items():
        xml = contenido[hojas[nombre]].decode("utf-8")

        def repl(m):
            ref, attrs, f = m.groups()
            if ref not in vals:
                return m.group(0)
            v = vals[ref]
            attrs = re.sub(r'\s+t="[^"]*"', "", attrs)
            if isinstance(v, bool):
                return f'<c r="{ref}"{attrs} t="b"><f>{f}</f><v>{int(v)}</v></c>'
            if isinstance(v, (int, float)):
                return f'<c r="{ref}"{attrs}><f>{f}</f><v>{v}</v></c>'
            return f'<c r="{ref}"{attrs} t="str"><f>{f}</f><v>{escape("" if v is None else str(v))}</v></c>'

        xml, n = patron.subn(repl, xml)
        if n != len(vals):
            raise SystemExit(f"{nombre}: {n} celdas con fórmula en el XML y {len(vals)} valores calculados")
        total += n
        contenido[hojas[nombre]] = xml.encode("utf-8")
    tmp = ruta + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for i in infos:
            z.writestr(i, contenido[i.filename])
    os.replace(tmp, ruta)
    return total


def guardar(wb, nombre):
    ruta = os.path.join(OUT, nombre)
    wb.calculation.fullCalcOnLoad = True
    wb.save(ruta)
    valores = calcular(ruta)
    n = inyectar(ruta, valores)
    errores = [(h, c, v) for h, d in valores.items() for c, v in d.items()
               if isinstance(v, str) and v.startswith("#")]
    print(f"{nombre}: {n} fórmulas calculadas; errores: {errores or 'ninguno'}")
    return valores

# ---------- A1.4 ----------

def libro_a14(t, refs):
    wb = Workbook()
    ws = wb.active
    ws.title = "Inventario"
    enc, filas = t["A1.4-inventario-activos"]
    titulo(ws, "A1.4 Inventario de activos de información",
           f"Caso: {CASO}. La columna Origen del dato indica de dónde proviene cada descripción: fuentes oficiales 🟢, "
           "elementos generados para la réplica 🟣 o ambos 🟢🟣. La columna Fuente da la cita o el identificador del "
           "registro de procedencia (05_registro_procedencia_datos.md). La unidad responsable es una asignación del "
           "analista ⚪ basada en el organigrama 🟢. Etiquetas y referencias en la hoja Notas.",
           len(enc))
    encabezado(ws, 4, enc, [9, 22, 30, 62, 28, 12, 26])
    for i, fila in enumerate(filas, start=5):
        for k, v in enumerate(fila, start=1):
            celda(ws, i, k, v, alin=CENTRO if k in (1, 6) else ARRIBA)
    ws.freeze_panes = "B5"
    ult_inv = 4 + len(filas)
    ws.auto_filter.ref = f"A4:G{ult_inv}"
    # Cobertura por categoría de la guía y por origen del dato, calculadas con fórmulas
    _, cob = t["A1.3-cobertura-categorias"]
    cats = [f[0] for f in cob if f[0] != "Total"]
    encabezado(ws, 4, ["Categoría de la guía", "Activos"], [30, 10], col0=9)
    for k, cat in enumerate(cats, start=5):
        celda(ws, k, 9, cat)
        celda(ws, k, 10, f"=COUNTIF($B$5:$B${ult_inv},I{k})", alin=CENTRO)
    rt = 5 + len(cats)
    celda(ws, rt, 9, "Total", F_NEG)
    celda(ws, rt, 10, f"=SUM(J5:J{rt - 1})", F_NEG, CENTRO)
    r0 = rt + 2
    encabezado(ws, r0, ["Origen del dato", "Activos"], col0=9)
    for k, (et, nombre) in enumerate([("🟢", "público verificado"), ("🟢🟣", "mixto"), ("🟣", "generado")], start=r0 + 1):
        celda(ws, k, 9, f"{et} {nombre}")
        celda(ws, k, 10, f'=COUNTIF($F$5:$F${ult_inv},"{et}")', alin=CENTRO)
    celda(ws, r0 + 4, 9, "Total", F_NEG)
    celda(ws, r0 + 4, 10, f"=SUM(J{r0 + 1}:J{r0 + 3})", F_NEG, CENTRO)

    ws2 = wb.create_sheet("Clasificación CID")
    _, cid = t["A1.4-clasificacion-cid"]
    titulo(ws2, "A1.4 Clasificación de los activos según confidencialidad, integridad y disponibilidad",
           "Valoración del analista ⚪ en escala de 1 a 3 (hoja Escala CID). Criticidad según la suma C + I + D: "
           "3 a 4 Bajo, 5 a 6 Medio, 7 a 8 Alto y 9 Crítico. Texto azul: valoraciones editables; Activo, "
           "Total y Criticidad se calculan con fórmulas. La justificación resume el criterio del analista ⚪.", 8, 30)
    encabezado(ws2, 4, ["ID", "Activo", "Confidencialidad (C)", "Integridad (I)", "Disponibilidad (D)",
                        "Total (C + I + D)", "Criticidad", "Justificación ⚪"], [9, 40, 16, 13, 16, 15, 12, 72])
    for i, fila in enumerate(cid, start=5):
        celda(ws2, i, 1, fila[0], alin=CENTRO)
        celda(ws2, i, 2, f"=INDEX(Inventario!$C$5:$C$200,MATCH($A{i},Inventario!$A$5:$A$200,0))", F_LINK)
        for k in (3, 4, 5):
            celda(ws2, i, k, int(fila[k - 1]), F_IN, CENTRO)
        celda(ws2, i, 6, f"=SUM(C{i}:E{i})", alin=CENTRO)
        celda(ws2, i, 7, f'=IF(F{i}>=9,"Crítico",IF(F{i}>=7,"Alto",IF(F{i}>=5,"Medio","Bajo")))', alin=CENTRO)
        celda(ws2, i, 8, fila[7])
    ult = 4 + len(cid)
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="3", showErrorMessage=True,
                        errorTitle="Valor no válido", error="Use un número entero de 1 a 3.")
    ws2.add_data_validation(dv)
    dv.add(f"C5:E{ult}")
    for nombre, color in COLOR.items():
        ws2.conditional_formatting.add(f"G5:G{ult}", FormulaRule(formula=[f'$G5="{nombre}"'], fill=solido(color)))
    encabezado(ws2, 4, ["Resumen por criticidad", "Activos"], [24, 10], col0=10)
    for k, nombre in enumerate(COLOR, start=5):
        c = celda(ws2, k, 10, nombre, alin=CENTRO)
        c.fill = solido(COLOR[nombre])
        celda(ws2, k, 11, f"=COUNTIF($G$5:$G${ult},J{k})", alin=CENTRO)
    celda(ws2, 9, 10, "Total", F_NEG, CENTRO)
    celda(ws2, 9, 11, "=SUM(K5:K8)", F_NEG, CENTRO)
    ws2.freeze_panes = "C5"

    ws3 = wb.create_sheet("Escala CID")
    enc3, escala = t["A1.4-escala-cid"]
    titulo(ws3, "Escala de valoración CID ⚪", "Criterios definidos por el analista para valorar cada dimensión.", 4, 18)
    encabezado(ws3, 4, enc3, [12, 42, 42, 42])
    for i, fila in enumerate(escala, start=5):
        for k, v in enumerate(fila, start=1):
            celda(ws3, i, k, v, F_NEG if k == 1 else F_TXT)
    r = 6 + len(escala)
    encabezado(ws3, r, ["Suma C + I + D", "Criticidad"])
    for rango, nombre in [("3 a 4", "Bajo"), ("5 a 6", "Medio"), ("7 a 8", "Alto"), ("9", "Crítico")]:
        r += 1
        celda(ws3, r, 1, rango, alin=CENTRO)
        celda(ws3, r, 2, nombre, alin=CENTRO).fill = solido(COLOR[nombre])

    citas = []
    for fila in filas:
        for c in fila[6].split(";"):
            c = c.strip()
            if c in PREFIJOS and c not in citas:
                citas.append(c)
    orden = list(PREFIJOS)
    hoja_notas(wb, "Actividades 1.3 y 1.4: inventario de activos y clasificación según confidencialidad, "
                   "integridad y disponibilidad.", sorted(citas, key=orden.index), t, refs)
    return wb

# ---------- A2.4 ----------

def libro_a24(t, refs):
    wb = Workbook()
    ws = wb.active
    ws.title = "Activo-control"
    enc, filas = t["A2.4-tabla-activo-control"]
    titulo(ws, "A2.4 Activo → amenaza → vulnerabilidad → impacto → control → NIST CSF 2.0 → origen",
           "Vulnerabilidades supuestas para la réplica 🟣 (código G del registro de procedencia); impactos y controles: "
           "juicio del analista ⚪. Controles de ISO/IEC 27002:2022 y CIS Controls v8 (IG1 salvo indicación); "
           "subcategorías de NIST CSF 2.0. El código Rxx remite a la matriz A3.3.",
           len(enc), 30)
    encabezado(ws, 4, enc, [30, 28, 36, 36, 46, 20, 30])
    for i, fila in enumerate(filas, start=5):
        for k, v in enumerate(fila, start=1):
            celda(ws, i, k, v, alin=ARRIBA)
    ws.freeze_panes = "B5"
    ws.auto_filter.ref = f"A4:{get_column_letter(len(enc))}{4 + len(filas)}"
    hoja_notas(wb, "Actividad 2.4: tabla relacional de activo, amenaza, vulnerabilidad, impacto, control, "
                   "NIST CSF 2.0 y origen del dato.",
               ["GPN, s. f.-a", "GPN, 2026a", "GPN, 2026c", "GPN, 2026d", "ISO/IEC 27002:2022",
                "CIS, 2021", "CIS, s. f.", "NIST, 2024"], t, refs)
    return wb

# ---------- A3.3 ----------

COLOR_R = {"Crítico": COLOR["Crítico"], "Alto": COLOR["Alto"], "Moderado": COLOR["Medio"], "Bajo": COLOR["Bajo"]}


def libro_a33(t, refs):
    wb = Workbook()
    ws = wb.active
    ws.title = "Matriz"
    _, filas = t["A3.3-matriz-riesgos"]
    titulo(ws, "A3.3 Matriz de riesgos",
           "Nivel de riesgo = probabilidad × impacto, en escalas de 1 a 5 (hoja Escalas). Clasificación: 1 a 4 bajo, "
           "5 a 9 moderado, 10 a 15 alto y 16 a 25 crítico. Vulnerabilidades supuestas para la réplica 🟣 salvo "
           "indicación; probabilidad e impacto son estimaciones del analista ⚪. Texto azul: valoraciones editables. "
           f"Las filas {5 + len(filas)} a {FILAS_MATRIZ} tienen fórmulas preparadas para los riesgos de las entregas 2, 3 y 4.",
           11, 44)
    encabezado(ws, 4, ["ID", "Activo afectado", "Amenaza", "Vulnerabilidad", "Probabilidad (1 a 5)",
                       "Impacto (1 a 5)", "Nivel de riesgo (P × I)", "Clasificación",
                       "Tratamiento (opción y medida)", "Plazo", "Origen del dato"], [7, 28, 28, 38, 13, 11, 13, 13, 52, 20, 40])
    for i in range(5, FILAS_MATRIZ + 1):
        fila = filas[i - 5] if i - 5 < len(filas) else [""] * 11
        celda(ws, i, 1, fila[0] or None, alin=CENTRO)
        for k in (2, 3, 4):
            celda(ws, i, k, fila[k - 1] or None)
        for k in (5, 6):
            celda(ws, i, k, int(fila[k - 1]) if fila[k - 1] else None, F_IN, CENTRO)
        celda(ws, i, 7, f'=IF(OR(E{i}="",F{i}=""),"",E{i}*F{i})', alin=CENTRO)
        celda(ws, i, 8, f'=IF(G{i}="","",IF(G{i}>=16,"Crítico",IF(G{i}>=10,"Alto",IF(G{i}>=5,"Moderado","Bajo"))))',
              alin=CENTRO)
        celda(ws, i, 9, fila[8] or None)
        celda(ws, i, 10, fila[9] or None)
        celda(ws, i, 11, fila[10] or None)
    rango = f"G5:H{FILAS_MATRIZ}"
    for nombre, (lo, hi) in {"Crítico": (16, 25), "Alto": (10, 15), "Moderado": (5, 9), "Bajo": (1, 4)}.items():
        ws.conditional_formatting.add(rango, FormulaRule(
            formula=[f"AND(ISNUMBER($G5),$G5>={lo},$G5<={hi})"], fill=solido(COLOR_R[nombre])))
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", showErrorMessage=True,
                        errorTitle="Valor no válido", error="Use un número entero de 1 a 5.")
    ws.add_data_validation(dv)
    dv.add(f"E5:F{FILAS_MATRIZ}")
    ws.freeze_panes = "B5"
    ws.auto_filter.ref = f"A4:K{FILAS_MATRIZ}"

    enc_e, escalas = t["A3.3-escalas"]
    nombre_p = {int(f[0]): f[1].split(":")[0] for f in escalas}
    nombre_i = {int(f[0]): f[2].split(":")[0] for f in escalas}

    wm = wb.create_sheet("Mapa de calor")
    titulo(wm, "A3.3 Mapa de calor de riesgos",
           "Cada celda muestra el nivel (P × I), su clasificación (C crítico, A alto, M medio, B bajo) y los riesgos "
           "de la hoja Matriz ubicados en ella. Se actualiza al cambiar la probabilidad o el impacto en la Matriz.", 7, 30)
    wm.merge_cells("C3:G3")
    encabezado(wm, 3, ["Probabilidad"], col0=3)
    for c in "DEFG":
        wm[f"{c}3"].fill, wm[f"{c}3"].border = R_HDR, BORDE
    wm.merge_cells("A5:A9")
    encabezado(wm, 4, [None, None], col0=1)
    wm["A5"] = "Impacto"
    for r in range(5, 10):
        wm[f"A{r}"].fill, wm[f"A{r}"].border = R_HDR, BORDE
    wm["A5"].font = F_HDR
    wm["A5"].alignment = Alignment(horizontal="center", vertical="center", text_rotation=90)
    for j, p in enumerate(range(1, 6)):
        c = wm.cell(4, 3 + j, p)
        c.font, c.fill, c.alignment, c.border = F_HDR, R_HDR, CENTRO, BORDE
        c.number_format = f'0" {nombre_p[p]}"'
    for k, imp in enumerate(range(5, 0, -1)):
        r = 5 + k
        c = wm.cell(r, 2, imp)
        c.font, c.fill, c.alignment, c.border = F_HDR, R_HDR, CENTRO, BORDE
        c.number_format = f'0" {nombre_i[imp]}"'
        wm.row_dimensions[r].height = 46
        for j in range(5):
            col = get_column_letter(3 + j)
            lvl = f"{col}$4*$B{r}"
            celda(wm, r, 3 + j,
                  f'={lvl}&" "&IF({lvl}>=16,"C",IF({lvl}>=10,"A",IF({lvl}>=5,"M","B")))'
                  f'&IF(Auxiliar!{col}{r}="","",": "&Auxiliar!{col}{r})', alin=CENTRO)
    for nombre, (lo, hi) in {"Crítico": (16, 25), "Alto": (10, 15), "Moderado": (5, 9), "Bajo": (1, 4)}.items():
        wm.conditional_formatting.add("C5:G9", FormulaRule(
            formula=[f"AND(C$4*$B5>={lo},C$4*$B5<={hi})"], fill=solido(COLOR_R[nombre])))
    wm.column_dimensions["A"].width = 6
    wm.column_dimensions["B"].width = 17
    for c in "CDEFG":
        wm.column_dimensions[c].width = 20
    encabezado(wm, 11, ["Clasificación", "Riesgos"], col0=2)
    for k, (nombre, rng) in enumerate([("Crítico", "16 a 25"), ("Alto", "10 a 15"), ("Moderado", "5 a 9"),
                                       ("Bajo", "1 a 4")], start=12):
        celda(wm, k, 2, f"{nombre} ({rng})", alin=CENTRO).fill = solido(COLOR_R[nombre])
        celda(wm, k, 3, f'=COUNTIF(Matriz!$H$5:$H${FILAS_MATRIZ},"{nombre}")', alin=CENTRO)
    celda(wm, 16, 2, "Total", F_NEG, CENTRO)
    celda(wm, 16, 3, "=SUM(C12:C15)", F_NEG, CENTRO)

    we = wb.create_sheet("Escalas")
    titulo(we, "Escalas de probabilidad e impacto ⚪", "Criterios definidos por el analista para estimar cada riesgo.", 3, 18)
    encabezado(we, 4, enc_e, [10, 48, 70])
    for i, fila in enumerate(escalas, start=5):
        celda(we, i, 1, int(fila[0]), F_NEG, CENTRO)
        celda(we, i, 2, fila[1])
        celda(we, i, 3, fila[2])
    r = 6 + len(escalas)
    encabezado(we, r, ["Nivel (P × I)", "Clasificación"])
    for rng, nombre in [("1 a 4", "Bajo"), ("5 a 9", "Moderado"), ("10 a 15", "Alto"), ("16 a 25", "Crítico")]:
        r += 1
        celda(we, r, 1, rng, alin=CENTRO)
        celda(we, r, 2, nombre, alin=CENTRO).fill = solido(COLOR_R[nombre])

    wp = wb.create_sheet("Priorización")
    enc_p, prior = t["A3.4-priorizacion"]
    titulo(wp, "3.4 Priorización de los riesgos",
           "Criterios: nivel, impacto en la operación y costo / esfuerzo. Valoraciones y horizontes: juicio del analista ⚪. Los identificadores remiten a la hoja Matriz.", 7, 18)
    encabezado(wp, 4, enc_p, [8, 9, 13, 44, 16, 22, 70])
    for i, fila in enumerate(prior, start=5):
        for k, v in enumerate(fila, start=1):
            celda(wp, i, k, v, F_NEG if k == 1 else F_TXT)

    wr = wb.create_sheet("Hoja de ruta")
    enc_r, ruta = t["A3.4-hoja-ruta"]
    titulo(wr, "3.4 Hoja de ruta de tratamiento por horizontes ⚪",
           "Horizontes 0–30 días, 1–3 meses y 3–6 meses. Responsables: roles, no personas. Indicadores: propuestas del analista.", 6, 18)
    encabezado(wr, 4, enc_r, [13, 62, 16, 30, 16, 46])
    for i, fila in enumerate(ruta, start=5):
        for k, v in enumerate(fila, start=1):
            celda(wr, i, k, v, F_NEG if k == 1 else F_TXT)
    wr.freeze_panes = "A5"

    wt = wb.create_sheet("Plan de tratamiento")
    enc_t, plan = t["A3.4-plan-tratamiento"]
    titulo(wt, "3.4 Plan de tratamiento y riesgo residual estimado ⚪",
           "Probabilidad e impacto residuales: estimación del analista tras aplicar las medidas de la sección 2.3, "
           "no una medición. Texto azul: valoraciones editables; el nivel y la clasificación se calculan. "
           "El nivel inicial se toma de la hoja Matriz.", 9, 30)
    encabezado(wt, 4, enc_t, [9, 11, 22, 26, 30, 11, 11, 11, 14])
    for i, fila in enumerate(plan, start=5):
        celda(wt, i, 1, fila[0], F_NEG, CENTRO)
        celda(wt, i, 2, f'=INDEX(Matriz!$G$5:$G${FILAS_MATRIZ},MATCH(A{i},Matriz!$A$5:$A${FILAS_MATRIZ},0))', alin=CENTRO)
        for k in (3, 4, 5):
            celda(wt, i, k, fila[k - 1])
        for k in (6, 7):
            celda(wt, i, k, int(fila[k - 1]), F_IN, CENTRO)
        celda(wt, i, 8, f"=F{i}*G{i}", alin=CENTRO)
        celda(wt, i, 9, f'=IF(H{i}>=16,"Crítico",IF(H{i}>=10,"Alto",IF(H{i}>=5,"Moderado","Bajo")))', alin=CENTRO)
    ult = 4 + len(plan)
    for nombre, (lo, hi) in {"Crítico": (16, 25), "Alto": (10, 15), "Moderado": (5, 9), "Bajo": (1, 4)}.items():
        for rng, col in ((f"B5:B{ult}", "B"), (f"H5:I{ult}", "H")):
            wt.conditional_formatting.add(rng, FormulaRule(
                formula=[f"AND(ISNUMBER(${col}5),${col}5>={lo},${col}5<={hi})"], fill=solido(COLOR_R[nombre])))
    dv2 = DataValidation(type="whole", operator="between", formula1="1", formula2="5", showErrorMessage=True,
                         errorTitle="Valor no válido", error="Use un número entero de 1 a 5.")
    wt.add_data_validation(dv2)
    dv2.add(f"F5:G{ult}")
    encabezado(wt, ult + 2, ["Clasificación", "Inicial", "Residual"], col0=2)
    for k, nombre in enumerate(list(COLOR_R), start=ult + 3):
        celda(wt, k, 2, nombre, alin=CENTRO).fill = solido(COLOR_R[nombre])
        celda(wt, k, 3, f'=COUNTIF(Matriz!$H$5:$H${FILAS_MATRIZ},B{k})', alin=CENTRO)
        celda(wt, k, 4, f'=COUNTIF($I$5:$I${ult},B{k})', alin=CENTRO)
    celda(wt, ult + 7, 2, "Total", F_NEG, CENTRO)
    celda(wt, ult + 7, 3, f"=SUM(C{ult + 3}:C{ult + 6})", F_NEG, CENTRO)
    celda(wt, ult + 7, 4, f"=SUM(D{ult + 3}:D{ult + 6})", F_NEG, CENTRO)
    wt.freeze_panes = "B5"

    hoja_notas(wb, "Actividades 3.3 y 3.4: matriz de riesgos, mapa de calor, priorización y plan de tratamiento.",
               ["GPN, 2026a", "GPN, 2026c", "ISO/IEC 27005:2022"], t, refs)

    wa = wb.create_sheet("Auxiliar")
    titulo(wa, "Auxiliar: riesgos de la hoja Matriz por celda del mapa de calor (no editar)", None, 7)
    for j in range(5):
        col = get_column_letter(3 + j)
        wa[f"{col}4"] = f"='Mapa de calor'!{col}4"
    for k in range(5):
        r = 5 + k
        wa[f"B{r}"] = f"='Mapa de calor'!B{r}"
        for j in range(5):
            col = get_column_letter(3 + j)
            # Cada riesgo de la celda aporta ", ID"; MID quita el primer separador.
            terminos = "&".join(
                f'IF(AND(Matriz!$E${n}={col}$4,Matriz!$F${n}=$B{r}),", "&Matriz!$A${n},"")'
                for n in range(5, FILAS_MATRIZ + 1))
            wa[f"{col}{r}"] = f"=MID({terminos},3,2000)"
            if len(wa[f"{col}{r}"].value) > 8000:
                raise SystemExit("fórmula auxiliar demasiado larga para Excel")
    return wb

# ---------- verificación contra el documento ----------

def verificar(t, v14, v33):
    fallos = []
    for i, f in enumerate(t["A1.4-clasificacion-cid"][1], start=5):
        got = (v14["Clasificación CID"][f"B{i}"], v14["Clasificación CID"][f"F{i}"], v14["Clasificación CID"][f"G{i}"])
        if got != (f[1], int(f[5]), f[6]):
            fallos.append(("CID", f[0], got, f[1:]))
    for i, f in enumerate(t["A3.3-matriz-riesgos"][1], start=5):
        got = (v33["Matriz"][f"G{i}"], v33["Matriz"][f"H{i}"])
        if got != (int(f[6]), f[7]):
            fallos.append(("Matriz", f[0], got, (f[6], f[7])))
    for k, f in enumerate(t["A3.3-mapa-calor"][1]):
        for j in range(5):
            got = v33["Mapa de calor"][f"{get_column_letter(3 + j)}{5 + k}"]
            if got != f[1 + j]:
                fallos.append(("Mapa", f[0], j + 1, got, f[1 + j]))
    for i, f in enumerate(t["A3.4-plan-tratamiento"][1], start=5):
        got = (v33["Plan de tratamiento"][f"B{i}"], v33["Plan de tratamiento"][f"H{i}"], v33["Plan de tratamiento"][f"I{i}"])
        if got != (int(f[1]), int(f[7]), f[8]):
            fallos.append(("Plan", f[0], got, (f[1], f[7], f[8])))
    _, cob = t["A1.3-cobertura-categorias"]
    for k, f in enumerate(cob, start=5):
        got = v14["Inventario"][f"J{k}"]
        if got != int(f[2]):
            fallos.append(("Cobertura", f[0], got, f[2]))
    print("Verificación contra el documento:", "sin diferencias" if not fallos else fallos)
    print("Resumen CID:", {c: v14["Clasificación CID"][f"K{r}"] for r, c in zip(range(5, 10), list(COLOR) + ["Total"])})
    print("Resumen origen:", {e: v14["Inventario"][f"J{r}"] for r, e in zip(range(17, 21), ["🟢", "🟢🟣", "🟣", "Total"])})
    print("Resumen riesgos:", {c: v33["Mapa de calor"][f"C{r}"] for r, c in zip(range(12, 17), list(COLOR_R) + ["Total"])})
    ult = 4 + len(t["A3.4-plan-tratamiento"][1])
    print("Resumen residual:", {c: v33["Plan de tratamiento"][f"D{r}"] for r, c in zip(range(ult + 3, ult + 8), list(COLOR_R) + ["Total"])})


t = leer_tablas(MD)
refs = leer_referencias(MD)
v14 = guardar(libro_a14(t, refs), "A1.4-inventario-activos.xlsx")
guardar(libro_a24(t, refs), "A2.4-tabla-activo-control.xlsx")
v33 = guardar(libro_a33(t, refs), "A3.3-matriz-riesgos.xlsx")
verificar(t, v14, v33)
