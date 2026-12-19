"""Vuelca documento/INFORME_AVANCE_01.md en la plantilla oficial "Formato Informe CPE-UEA.docx".

Uso (desde la carpeta de la entrega):
  uv run --no-project --python 3.12 --with python-docx python herramientas/exportar_informe_cpe_uea.py \
      "herramientas/Formato Informe CPE-UEA.docx" documento/INFORME_AVANCE_01.md documento/INFORME_AVANCE_01.docx

Qué hace:
- Completa la portada de la plantilla (carrera, estudiantes, asignatura, fecha, práctica, título).
- Escribe cada apartado del Markdown en la celda que le corresponde (Introducción, Desarrollo o
  procedimiento, Resultados, Conclusiones, Bibliografía y Anexos) con encabezados en niveles APA 7.
- Las tablas de 7 o más columnas (y la hoja de ruta) pasan al Anexo D, en hojas horizontales
  después de la hoja de firmas; en el texto queda la remisión "Tabla N, Anexo D".
- Tablas y figuras llevan el rótulo APA 7: "Tabla N" en negrita y el título en cursiva encima.
Después se genera el PDF con herramientas/exportar_pdf.ps1.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

PLANTILLA, MD, OUT = (Path(a) for a in sys.argv[1:4])
BASE = MD.parent
FUENTE = "Arial"
CUERPO = 10
EMOJI = re.compile("([\U0001F300-\U0001FAFF☀-➿️]+)")
ANCHO_CELDA = 13.5   # cm útiles dentro de las celdas de contenido
ANCHO_ANEXO = 23.8   # cm útiles en las hojas horizontales

ESTUDIANTES = [
    "GREFA CALAPUCHA JOHNNY GUILLERMO",
    "GUTIERRES ARROBO MARIA FERNANDA",
    "TOALA COLUMBA ESTEFANY GABRIELA",
]
DOCENTE = "FERNANDEZ SANCHEZ EDWIN GUSTAVO"
CARRERA = "INGENIERÍA EN TECNOLOGÍA DE INFORMACIÓN"
ASIGNATURA = "Seguridad Informática (UEA-L-UFPTI-015)"
FECHA = "19 de diciembre de 2026"
PRACTICA = "1 (Guía de Prácticas #01, Entrega 01)"
TITULO = ("Diseño, análisis y evaluación de un esquema integral de seguridad informática para sistemas web, "
          "bases de datos y redes LAN e inalámbricas en un entorno organizacional controlado. "
          "Entrega 01: fundamentos y riesgos (actividades 1, 2 y 3). Caso: Gobernación de Napo.")

# Título APA de cada tabla del Markdown, por orden de aparición (la 1, "Datos informativos", va en la portada).
TITULOS = {
    2: "Etiquetas de procedencia de los datos",
    3: "Resumen de los resultados de la entrega",
    4: "Contexto general de la Gobernación de Napo",
    5: "Inventario de activos de información",
    6: "Cobertura de las categorías de activos de la guía",
    7: "Escala de clasificación de la información (CID)",
    8: "Clasificación de los activos según confidencialidad, integridad y disponibilidad",
    9: "Elementos exigidos del diagrama y su representación",
    10: "Conceptos básicos de seguridad aplicados al caso",
    11: "Cláusulas de ISO/IEC 27001:2022 aplicadas al caso",
    12: "Controles de ISO/IEC 27002:2022 aplicados al caso",
    13: "Subcategorías de NIST CSF 2.0 aplicadas al caso",
    14: "Salvaguardas de CIS Controls v8 (IG1) adoptadas",
    15: "Políticas internas propuestas",
    16: "Medidas de seguridad física y lógica aplicables",
    17: "Relación entre activo, amenaza, vulnerabilidad, impacto y control",
    18: "Justificación de los controles prioritarios",
    19: "Amenazas internas y externas",
    20: "Perfiles de posibles atacantes",
    21: "Escalas de probabilidad e impacto",
    22: "Matriz de riesgos de 5×5",
    23: "Justificación de la probabilidad y del impacto de cada riesgo",
    24: "Mapa de calor de los riesgos",
    25: "Criterios de priorización",
    26: "Priorización de los riesgos",
    27: "Hoja de ruta de tratamiento por horizonte",
    28: "Plan de tratamiento y riesgo residual estimado",
    29: "Evidencias del trabajo",
    30: "Verificación de los identificadores de control",
    31: "Glosario de siglas",
}
FORZAR_ANEXO = {27}
# Word no mantiene el rótulo junto a una tabla anidada en una celda: líneas en blanco que lo pasan a la
# página siguiente. Clave: número de tabla en el informe. Revisar en el PDF si cambia el texto.
EMPUJAR = {9: 3}
COLOR_NIVEL = {"C": "F4B6B6", "A": "F8D7A9", "M": "FFF2B3", "B": "D9EAD3"}

doc = Document(str(PLANTILLA))
principal = doc.tables[0]


# ---------- Utilidades de formato ----------
def fuente_run(run, tam=None, negrita=None, cursiva=None, color=None):
    run.font.name = FUENTE
    rpr = run._r.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FUENTE)
    if tam:
        run.font.size = Pt(tam)
    if negrita is not None:
        run.bold = negrita or None
    if cursiva is not None:
        run.italic = cursiva or None
    run.font.color.rgb = color if color is not None else RGBColor(0, 0, 0)


def emoji_run(run):
    rf = run._r.get_or_add_rPr().find(qn("w:rFonts"))
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), "Segoe UI Emoji")


def texto(par, s, negrita=False, cursiva=False, tam=CUERPO, color=None):
    for trozo in EMOJI.split(s):
        if not trozo:
            continue
        run = par.add_run(trozo)
        fuente_run(run, tam, negrita, cursiva, color)
        if EMOJI.fullmatch(trozo):
            emoji_run(run)


def hipervinculo(par, url, s, tam, negrita, cursiva):
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    run = par.add_run(s)
    fuente_run(run, tam, negrita, cursiva, RGBColor(0x05, 0x63, 0xC1))
    run.underline = True
    par._p.remove(run._r)
    h.append(run._r)
    par._p.append(h)


TOKEN = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)|\*\*(.+?)\*\*|(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])|`([^`]+)`")


def inline(par, s, negrita=False, cursiva=False, tam=CUERPO, color=None):
    pos = 0
    for m in TOKEN.finditer(s):
        if m.start() > pos:
            texto(par, s[pos:m.start()], negrita, cursiva, tam, color)
        if m.group(1) is not None:
            etiqueta, destino = m.group(1), m.group(2)
            if destino.startswith("http"):
                hipervinculo(par, destino, etiqueta, tam, negrita, cursiva)
            else:
                inline(par, etiqueta, negrita, cursiva, tam, color)
        elif m.group(3) is not None:
            inline(par, m.group(3), True, cursiva, tam, color)
        elif m.group(4) is not None:
            inline(par, m.group(4), negrita, True, tam, color)
        else:
            run = par.add_run(m.group(5))
            fuente_run(run, max((tam or CUERPO) - 1, 7))
            run.font.name = "Consolas"
        pos = m.end()
    if pos < len(s):
        texto(par, s[pos:], negrita, cursiva, tam, color)


def formato_par(p, alinear=None, antes=0, despues=6, interlineado=1.15, izq=None, primera=None, siguiente=False, salto=False):
    pf = p.paragraph_format
    pf.space_before = Pt(antes)
    pf.space_after = Pt(despues)
    pf.line_spacing = interlineado
    if alinear is not None:
        p.alignment = alinear
    if izq is not None:
        pf.left_indent = Cm(izq)
    if primera is not None:
        pf.first_line_indent = Cm(primera)
    if siguiente:
        pf.keep_with_next = True
    if salto:
        pf.page_break_before = True


def campo(par, instruccion, previo="", tam=9):
    partes = (("begin", None), (None, instruccion), ("separate", None), (None, previo), ("end", None))
    for tipo, extra in partes:
        run = par.add_run()
        fuente_run(run, tam)
        if tipo:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), tipo)
            run._r.append(fc)
        elif extra is instruccion:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = instruccion
            run._r.append(it)
        else:
            run.text = previo


def sombrear(celda, hex_color):
    tcpr = celda._tc.get_or_add_tcPr()
    for viejo in tcpr.findall(qn("w:shd")):
        tcpr.remove(viejo)
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hex_color)
    tcpr.append(sh)


def bordes_tabla(tbl, ancho_cm):
    tblpr = tbl._tbl.tblPr
    for tag in ("w:tblBorders", "w:tblLayout", "w:tblW", "w:tblStyle"):
        for e in tblpr.findall(qn(tag)):
            tblpr.remove(e)
    w = OxmlElement("w:tblW")
    w.set(qn("w:w"), str(int(ancho_cm * 567)))
    w.set(qn("w:type"), "dxa")
    tblpr.append(w)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblpr.append(lay)
    b = OxmlElement("w:tblBorders")
    for lado, sz, color in (("top", 8, "000000"), ("bottom", 8, "000000"), ("insideH", 4, "BFBFBF")):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), color)
        b.append(e)
    for lado in ("left", "right", "insideV"):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "nil")
        b.append(e)
    tblpr.append(b)
    mar = OxmlElement("w:tblCellMar")
    for lado in ("left", "right"):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:w"), "60")
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblpr.append(mar)


def borde_inferior_celda(celda, sz=8):
    tcpr = celda._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    e = OxmlElement("w:bottom")
    e.set(qn("w:val"), "single")
    e.set(qn("w:sz"), str(sz))
    e.set(qn("w:space"), "0")
    e.set(qn("w:color"), "000000")
    b.append(e)
    tcpr.append(b)


def fila_flags(fila, repetir=False):
    trpr = fila._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit")
    e.set(qn("w:val"), "true")
    trpr.append(e)
    if repetir:
        h = OxmlElement("w:tblHeader")
        h.set(qn("w:val"), "true")
        trpr.append(h)


# ---------- Lectura del Markdown ----------
def celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def analizar(lineas):
    """Convierte líneas Markdown en bloques: (tipo, datos)."""
    bloques, i = [], 0
    while i < len(lineas):
        ln = lineas[i]
        if not ln.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,6}) (.+)$", ln)
        if m:
            bloques.append(("h", (len(m.group(1)), re.sub(r"[*`]", "", m.group(2).strip()))))
            i += 1
            continue
        m = re.match(r"^!\[(.*?)\]\((.+?)\)$", ln.strip())
        if m:
            bloques.append(("img", (m.group(1), m.group(2))))
            i += 1
            continue
        if ln.startswith("|") and i + 1 < len(lineas) and re.match(r"^\|[ :\-|]+\|\s*$", lineas[i + 1]):
            j = i
            while j < len(lineas) and lineas[j].startswith("|"):
                j += 1
            bloques.append(("tabla", [celdas(x) for x in lineas[i:j] if not re.match(r"^\|[ :\-|]+\|\s*$", x)]))
            i = j
            continue
        if ln.startswith(">"):
            partes = []
            while i < len(lineas) and lineas[i].startswith(">"):
                partes.append(lineas[i].lstrip("> ").strip())
                i += 1
            bloques.append(("cita", " ".join(partes)))
            continue
        if re.match(r"^- ", ln):
            items = []
            while i < len(lineas) and re.match(r"^- ", lineas[i]):
                items.append(lineas[i][2:])
                i += 1
            bloques.append(("ul", items))
            continue
        if re.match(r"^\d+\. ", ln):
            items = []
            while i < len(lineas) and re.match(r"^\d+\. ", lineas[i]):
                items.append(re.match(r"^(\d+)\. (.*)$", lineas[i]).groups())
                i += 1
            bloques.append(("ol", items))
            continue
        partes = []
        while i < len(lineas) and lineas[i].strip() and not re.match(r"^(#{1,6} |\||> |- |\d+\. |!\[)", lineas[i]):
            partes.append(lineas[i].strip())
            i += 1
        bloques.append(("p", partes))
    return bloques


lineas = MD.read_text(encoding="utf-8").split("\n")
secciones, actual = {}, None
for ln in lineas:
    m = re.match(r"^## (.+)$", ln)
    if m:
        actual = m.group(1).strip()
        secciones[actual] = []
    elif actual:
        secciones[actual].append(ln)

# Numeración global de tablas por orden de aparición en el Markdown (la 1 es la portada)
contador_md = 1
anexo_items = []   # ("tabla", num, titulo, filas) o ("fig", num, titulo, alt, ruta)
tabla_num = 0
fig_num = 0


# ---------- Escritura dentro de una celda ----------
class Destino:
    """Celda de la plantilla que se rellena párrafo a párrafo."""

    def __init__(self, celda, ancho):
        self.celda, self.ancho, self.usado = celda, ancho, False
        tcpr = celda._tc.get_or_add_tcPr()
        va = tcpr.find(qn("w:vAlign"))
        if va is not None:
            va.set(qn("w:val"), "top")
        celda.paragraphs[0].paragraph_format.space_after = Pt(0)

    def par(self):
        if not self.usado:
            self.usado = True
            p = self.celda.paragraphs[0]
            for r in list(p.runs):
                p._p.remove(r._r)
            p.paragraph_format.line_spacing = 1.15
            return p
        return self.celda.add_paragraph()


def titulo_apa(dest, nivel, txt):
    p = dest.par()
    if nivel == 1:
        formato_par(p, WD_ALIGN_PARAGRAPH.CENTER, 10, 6, siguiente=True)
        inline(p, txt, True, False, CUERPO + 1)
    elif nivel == 2:
        formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 8, 4, siguiente=True)
        inline(p, txt, True, False, CUERPO + 0.5)
    else:
        formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 6, 3, siguiente=True)
        inline(p, txt, True, True, CUERPO)


def rotulo(dest, tipo, num, titulo, salto=False):
    p = dest.par()
    formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 6, 0, 1.0, siguiente=True, salto=salto)
    texto(p, f"{tipo} {num}", True, False, CUERPO)
    p2 = dest.par()
    formato_par(p2, WD_ALIGN_PARAGRAPH.LEFT, 0, 4, 1.0, siguiente=True)
    texto(p2, titulo, False, True, CUERPO)


def pesos(filas, n):
    ps = []
    for j in range(n):
        largo = [len(re.sub(r"[*`]|\]\([^)]*\)", "", (f[j] if j < len(f) else ""))) for f in filas]
        media = sum(largo) / len(largo)
        ps.append(max(5.0, min(55.0, 0.6 * media + 0.4 * max(largo))) ** 0.8)
    return ps


def anchos_columnas(filas, n, ancho, tam):
    """Reparte el ancho según el texto, sin que ninguna columna parta su palabra más larga."""
    minimos = []
    for j in range(n):
        larga = 1
        for k, f in enumerate(filas):
            limpio = re.sub(r"\]\([^)]*\)|[*`\[]", "", f[j] if j < len(f) else "")
            for palabra in limpio.split():
                largo = len(palabra) * (1.12 if k == 0 else 1.0)   # el encabezado va en negrita
                larga = max(larga, min(largo, 17))
        minimos.append(larga * tam * 0.0205 + 0.26)
    ps = pesos(filas, n)
    anchos = [ancho * p / sum(ps) for p in ps]
    if sum(minimos) >= ancho:
        return [ancho * m / sum(minimos) for m in minimos]
    fijos = set()
    while True:
        libre = ancho - sum(minimos[j] for j in fijos)
        total = sum(ps[j] for j in range(n) if j not in fijos)
        anchos = [minimos[j] if j in fijos else libre * ps[j] / total for j in range(n)]
        cortas = {j for j in range(n) if j not in fijos and anchos[j] < minimos[j]}
        if not cortas:
            return anchos
        fijos |= cortas


def dibujar_tabla(dest, filas, num):
    n = len(filas[0])
    ancho = dest.ancho
    tam = 8.5 if n <= 3 else 8 if n <= 6 else 7.5
    if n >= 9 and ancho > 20:
        tam = 7.5
    t = dest.celda.add_table(rows=1, cols=n) if hasattr(dest.celda, "add_table") and not isinstance(dest, DestinoDoc) else doc.add_table(rows=1, cols=n)
    bordes_tabla(t, ancho)
    anchos = anchos_columnas(filas, n, ancho, tam)
    mapa = filas[0][0].startswith("Impacto \\ Probabilidad")
    for i, c in enumerate(filas[0]):
        cel = t.rows[0].cells[i]
        cel.width = Cm(anchos[i])
        p = cel.paragraphs[0]
        formato_par(p, WD_ALIGN_PARAGRAPH.CENTER if mapa else WD_ALIGN_PARAGRAPH.LEFT, 1, 1, 1.0)
        inline(p, c, True, False, tam)
        borde_inferior_celda(cel)
    fila_flags(t.rows[0], repetir=True)
    for cel in t.rows[0].cells:   # el encabezado no se separa de la primera fila
        cel.paragraphs[0].paragraph_format.keep_with_next = True
    for f in filas[1:]:
        vals = list(f) + [""] * (n - len(f))
        fila = t.add_row()
        fila_flags(fila)
        for i in range(n):
            cel = fila.cells[i]
            cel.width = Cm(anchos[i])
            p = cel.paragraphs[0]
            formato_par(p, WD_ALIGN_PARAGRAPH.CENTER if (mapa and i) else WD_ALIGN_PARAGRAPH.LEFT, 1, 1, 1.0)
            inline(p, vals[i], mapa and i == 0, False, tam)
            if mapa and i:
                m = re.search(r"\d+ ([CAMB])\b", vals[i])
                if m:
                    sombrear(cel, COLOR_NIVEL[m.group(1)])
    return t


class DestinoDoc(Destino):
    """Cuerpo del documento (hojas horizontales del anexo)."""

    def __init__(self, ancho):
        self.celda, self.ancho, self.usado = None, ancho, True

    def par(self):
        return doc.add_paragraph()


def tabla_en_destino(dest, filas, num, titulo):
    if dest.celda is not None:
        for _ in range(EMPUJAR.get(num, 0)):
            formato_par(dest.par(), None, 0, 0, 1.0, siguiente=True)
    rotulo(dest, "Tabla", num, titulo)
    dibujar_tabla(dest, filas, num)
    if dest.celda is None:
        formato_par(dest.par(), None, 0, 4, 1.0)


def volcar(dest, bloques, mapa_niveles, biblio=False):
    global tabla_num, fig_num, contador_md
    for tipo, datos in bloques:
        if tipo == "h":
            nivel, txt = datos
            nivel_apa = mapa_niveles.get(nivel)
            if nivel_apa is None:
                continue
            titulo_apa(dest, nivel_apa, txt)
        elif tipo == "p":
            p = dest.par()
            if biblio and len(datos) == 1 and re.match(r"^[A-ZÁÉÍÓÚ]", datos[0]) and "(" in datos[0][:200] and not datos[0].startswith("Todas las referencias"):
                formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 6, izq=1.27, primera=-1.27)
            else:
                formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 6)
            if len(datos) > 1 and datos[0].startswith("**") and datos[0].endswith("**"):
                for k, parte in enumerate(datos):
                    if k:
                        p.add_run().add_break()
                    inline(p, parte)
            else:
                inline(p, " ".join(datos))
        elif tipo == "ul":
            for it in datos:
                p = dest.par()
                formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 3, izq=0.9, primera=-0.45)
                texto(p, "• ")
                inline(p, it)
        elif tipo == "ol":
            for num, resto in datos:
                p = dest.par()
                formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 3, izq=0.9, primera=-0.6)
                texto(p, f"{num}. ")
                inline(p, resto)
        elif tipo == "cita":
            p = dest.par()
            formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 6, izq=0.6)
            inline(p, datos, False, True)
        elif tipo == "img":
            fig_num += 1
            anexo_items.append(("fig", fig_num, datos[0], datos[1]))
            p = dest.par()
            formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 6)
            inline(p, f"El diagrama del entorno se presenta en la Figura {fig_num} del Anexo D.")
        elif tipo == "tabla":
            contador_md += 1
            titulo = TITULOS[contador_md]
            tabla_num += 1
            filas = datos
            if len(filas[0]) >= 7 or contador_md in FORZAR_ANEXO:
                anexo_items.append(("tabla", tabla_num, titulo, filas))
                p = dest.par()
                formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 6)
                inline(p, f"La Tabla {tabla_num}, «{titulo}», se presenta en el Anexo D.")
            else:
                tabla_en_destino(dest, filas, tabla_num, titulo)


# ---------- Portada ----------
def fijar_texto_portada(par, valor, salto=False):
    par.alignment = WD_ALIGN_PARAGRAPH.LEFT
    par.paragraph_format.line_spacing = 1.15
    valor = [" " + valor[0]] + valor[1:] if isinstance(valor, list) else " " + valor
    for v in ([valor] if not isinstance(valor, list) else valor):
        if salto:
            par.add_run().add_break()
        run = par.add_run(v)
        fuente_run(run, 10, False)
        salto = True


for p in doc.paragraphs:
    if "xxxxxx" in p.text:
        for r in p.runs:
            if "xxxxxx" in r.text:
                r.text = r.text.replace("xxxxxx", CARRERA)

filas_portada = principal.rows
fijar_texto_portada(filas_portada[1].cells[0].paragraphs[0], ESTUDIANTES)
fijar_texto_portada(filas_portada[2].cells[0].paragraphs[0], ASIGNATURA)
fijar_texto_portada(filas_portada[3].cells[0].paragraphs[0], FECHA)
fijar_texto_portada(filas_portada[4].cells[0].paragraphs[0], PRACTICA)
fijar_texto_portada(filas_portada[5].cells[0].paragraphs[0], TITULO)
# Quita la altura mínima de las filas de contenido y permite que se partan entre páginas
for fila in filas_portada[6:12]:
    trpr = fila._tr.get_or_add_trPr()
    for h in trpr.findall(qn("w:trHeight")):
        trpr.remove(h)
    for h in trpr.findall(qn("w:cantSplit")):
        trpr.remove(h)

for fila in filas_portada[6:12]:   # el rótulo de cada apartado se alinea arriba
    va = fila.cells[0]._tc.get_or_add_tcPr().find(qn("w:vAlign"))
    if va is not None:
        va.set(qn("w:val"), "top")

# ---------- Contenido ----------
def celda_de(rotulo_celda):
    for fila in filas_portada[6:12]:
        if fila.cells[0].text.strip().startswith(rotulo_celda):
            return fila.cells[-1]
    raise KeyError(rotulo_celda)


def bloques_de(*nombres):
    out = []
    for n in nombres:
        out += analizar(secciones[n])
    return out


NIV_INTRO = {3: 1, 4: 2, 5: 3}
dest = Destino(celda_de("Introducción"), ANCHO_CELDA)
volcar(dest, analizar(secciones["Introducción"]), NIV_INTRO)
titulo_apa(dest, 1, "Objetivos")
volcar(dest, analizar(secciones["Objetivos"]), {3: 2, 4: 3})

dest = Destino(celda_de("Desarrollo"), ANCHO_CELDA)
volcar(dest, analizar(secciones["Desarrollo"]), NIV_INTRO)

dest = Destino(celda_de("Resultados"), ANCHO_CELDA)
volcar(dest, analizar(secciones["Resultados"]), NIV_INTRO | {6: 3})

dest = Destino(celda_de("Conclusiones"), ANCHO_CELDA)
volcar(dest, analizar(secciones["Conclusiones parciales"]), {3: 1})

dest = Destino(celda_de("Bibliografía"), ANCHO_CELDA)
volcar(dest, analizar(secciones["Bibliografía"]), {}, biblio=True)

dest = Destino(celda_de("Anexos"), ANCHO_CELDA)
volcar(dest, analizar(secciones["Anexos"]), {3: 1})
p = dest.par()
formato_par(p, WD_ALIGN_PARAGRAPH.CENTER, 10, 6, siguiente=True)
inline(p, "Anexo D. Tablas y figura ampliadas", True, False, CUERPO + 1)
p = dest.par()
formato_par(p, WD_ALIGN_PARAGRAPH.LEFT, 0, 6)
inline(p, "Las tablas anchas y el diagrama se presentan en hojas horizontales, después de la hoja de firmas.")

# ---------- Firmas ----------
t_firmas = doc.tables[1]
for celda in t_firmas.rows[1].cells:
    par = celda.paragraphs[0]
    texto(par, "")
for celda, nombre in zip(t_firmas.rows[1].cells, ESTUDIANTES):
    par = celda.paragraphs[0]
    run = par.add_run(" " + nombre)
    fuente_run(run, 8, False)
for p in doc.paragraphs:
    if p.text.startswith("Firmas de los estudiantes"):
        p.paragraph_format.page_break_before = True   # la hoja de firmas queda completa en una página
    if p.text.startswith("Docente:"):
        run = p.add_run(DOCENTE)
        fuente_run(run, 10, False)

# ---------- Anexo D en hojas horizontales ----------
sec_p = doc.sections[0]
numeracion_hdr = sec_p.header.paragraphs[0]
numeracion_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
campo(numeracion_hdr, "PAGE", "1", 9)

sec = doc.add_section(WD_SECTION.NEW_PAGE)
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = sec_p.page_height, sec_p.page_width
sec.left_margin = sec.right_margin = Cm(2.0)
sec.top_margin = Cm(2.0)
sec.bottom_margin = Cm(1.8)
sec.header_distance = Cm(1.0)
sec.header.is_linked_to_previous = False
sec.footer.is_linked_to_previous = False
hp = sec.header.paragraphs[0]
for r in list(hp.runs):
    hp._p.remove(r._r)
for d in list(hp._p):
    if d.tag == qn("w:r"):
        hp._p.remove(d)
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
texto(hp, "Universidad Estatal Amazónica · Informe de prácticas · Página ", False, False, 9)
campo(hp, "PAGE", "1", 9)

dd = DestinoDoc(ANCHO_ANEXO)
p = doc.add_paragraph()
formato_par(p, WD_ALIGN_PARAGRAPH.CENTER, 0, 8, siguiente=True)
inline(p, "Anexo D. Tablas y figura ampliadas", True, False, 12)
previo_fig = False
for item in anexo_items:
    if item[0] == "tabla":
        _, num, titulo, filas = item
        if previo_fig:
            pb = doc.add_paragraph()
            formato_par(pb, None, 0, 0, 1.0, salto=True)
            previo_fig = False
        tabla_en_destino(dd, filas, num, titulo)
    else:
        _, num, alt, ruta = item
        pb = doc.add_paragraph()
        formato_par(pb, None, 0, 0, 1.0, salto=True)
        rotulo(dd, "Figura", num, "Diagrama general del entorno tecnológico de la Gobernación de Napo con los controles propuestos")
        pi = doc.add_paragraph()
        formato_par(pi, WD_ALIGN_PARAGRAPH.CENTER, 0, 4, 1.0, siguiente=True)
        pi.add_run().add_picture(str((BASE / ruta).resolve()), height=Cm(13.2))
        pn = doc.add_paragraph()
        formato_par(pn, WD_ALIGN_PARAGRAPH.LEFT, 0, 0, 1.0)
        texto(pn, "Nota. ", True, False, 9)
        inline(pn, "Réplica simulada con datos públicos 🟢 y generados 🟣, elaborada por los autores; "
                   "no es un diagrama interno de la Gobernación de Napo. Fuente: elaboración propia.", False, False, 9)
        previo_fig = True

doc.core_properties.title = "Informe de prácticas: Guía de Prácticas #01, Entrega 01"
doc.core_properties.subject = "Seguridad Informática UEA-L-UFPTI-015"
doc.core_properties.author = "Grefa Calapucha, Gutierres Arrobo y Toala Columba"
OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(str(OUT))
print("escrito", OUT, "| tablas:", tabla_num, "| en anexo:", sum(1 for x in anexo_items if x[0] == "tabla"))
