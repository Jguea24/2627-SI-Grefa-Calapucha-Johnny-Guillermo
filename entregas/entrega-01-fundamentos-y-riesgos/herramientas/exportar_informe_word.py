"""Convierte documento/INFORME_AVANCE_01.md en un documento de Word (.docx).

Uso (desde la carpeta de la entrega):
  uv run --no-project --python 3.12 --with python-docx python herramientas/exportar_informe_word.py documento/INFORME_AVANCE_01.md salida/INFORME_AVANCE_01.docx

El .docx resultante tiene un campo de tabla de contenido sin actualizar; el script
exportar_pdf.ps1 lo actualiza con Word y genera además el PDF.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

MD = Path(sys.argv[1])
OUT = Path(sys.argv[2])
BASE = MD.parent
FUENTE = "Times New Roman"
COLOR_ENC = RGBColor(0x0B, 0x3C, 0x49)
EMOJI = re.compile("([\U0001F300-\U0001FAFF☀-➿️]+)")

doc = Document()


# ---------- Estilos ----------
def fijar_fuente(style, tam=None, negrita=None, color=None):
    style.font.name = FUENTE
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FUENTE)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    if tam:
        style.font.size = Pt(tam)
    if negrita is not None:
        style.font.bold = negrita
    if color is not None:
        style.font.color.rgb = color


fijar_fuente(doc.styles["Normal"], 12)
doc.styles["Normal"].paragraph_format.space_after = Pt(6)
doc.styles["Normal"].paragraph_format.line_spacing = 1.15
for nombre, tam in (("Title", 20), ("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 12.5), ("Heading 4", 12)):
    fijar_fuente(doc.styles[nombre], tam, True, COLOR_ENC)
    doc.styles[nombre].paragraph_format.keep_with_next = True
doc.styles["Heading 1"].paragraph_format.space_before = Pt(18)
doc.styles["Heading 2"].paragraph_format.space_before = Pt(14)
doc.styles["Heading 3"].paragraph_format.space_before = Pt(12)
doc.styles["Heading 4"].paragraph_format.space_before = Pt(10)


def configurar_seccion(sec, horizontal=False):
    sec.page_height, sec.page_width = (Cm(21.0), Cm(29.7)) if horizontal else (Cm(29.7), Cm(21.0))
    sec.orientation = WD_ORIENT.LANDSCAPE if horizontal else WD_ORIENT.PORTRAIT
    sec.left_margin = sec.right_margin = Cm(2.0 if horizontal else 2.5)
    sec.top_margin = sec.bottom_margin = Cm(2.2 if horizontal else 2.5)


def ancho_util(sec):
    return sec.page_width - sec.left_margin - sec.right_margin


def campo(par, instruccion, texto_previo=""):
    for tipo, extra in (("begin", None), (None, instruccion), ("separate", None), (None, texto_previo), ("end", None)):
        run = par.add_run()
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
            run.text = texto_previo


configurar_seccion(doc.sections[0])
pie = doc.sections[0].footer.paragraphs[0]
pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = pie.add_run("Entrega 01 · Gobernación de Napo · Página ")
r.font.size = Pt(9)
campo(pie, "PAGE", "1")
for r in pie.runs:
    r.font.size = Pt(9)


# ---------- Inline ----------
def poner_fuente_emoji(run):
    rpr = run._r.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), "Segoe UI Emoji")


def texto(par, s, negrita=False, cursiva=False, tam=None, color=None, subrayado=False):
    for trozo in EMOJI.split(s):
        if not trozo:
            continue
        run = par.add_run(trozo)
        run.bold = negrita or None
        run.italic = cursiva or None
        run.underline = subrayado or None
        if tam:
            run.font.size = Pt(tam)
        if color is not None:
            run.font.color.rgb = color
        if EMOJI.fullmatch(trozo):
            poner_fuente_emoji(run)


def hipervinculo(par, url, s, tam=None, negrita=False, cursiva=False):
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    run = par.add_run(s)
    run.font.color.rgb = RGBColor(0x0B, 0x7A, 0x75)
    run.underline = True
    run.bold = negrita or None
    run.italic = cursiva or None
    if tam:
        run.font.size = Pt(tam)
    par._p.remove(run._r)
    h.append(run._r)
    par._p.append(h)


TOKEN = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)|\*\*(.+?)\*\*|(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])|`([^`]+)`")


def inline(par, s, negrita=False, cursiva=False, tam=None, color=None):
    pos = 0
    for m in TOKEN.finditer(s):
        if m.start() > pos:
            texto(par, s[pos:m.start()], negrita, cursiva, tam, color)
        if m.group(1) is not None:
            etiqueta, destino = m.group(1), m.group(2)
            if destino.startswith("http"):
                hipervinculo(par, destino, etiqueta, tam, negrita, cursiva)
            else:  # enlace interno o relativo: se deja el texto
                inline(par, etiqueta, negrita, cursiva, tam, color)
        elif m.group(3) is not None:
            inline(par, m.group(3), True, cursiva, tam, color)
        elif m.group(4) is not None:
            inline(par, m.group(4), negrita, True, tam, color)
        else:
            run = par.add_run(m.group(5))
            run.font.name = "Courier New"
            run.font.size = Pt((tam or 12) - 1)
        pos = m.end()
    if pos < len(s):
        texto(par, s[pos:], negrita, cursiva, tam, color)


# ---------- Bloques ----------
def sombrear(celda, hex_color):
    tcpr = celda._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hex_color)
    tcpr.append(sh)


def repetir_encabezado(fila):
    trpr = fila._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader")
    e.set(qn("w:val"), "true")
    trpr.append(e)


def no_partir_fila(fila):
    trpr = fila._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit")
    e.set(qn("w:val"), "true")
    trpr.append(e)


def celdas(linea):
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def tabla(filas):
    enc, cuerpo = celdas(filas[0]), filas[2:]
    n = len(enc)
    horizontal = n >= 7
    if horizontal:
        sec = doc.add_section(WD_SECTION.NEW_PAGE)
        configurar_seccion(sec, True)
    else:
        sec = doc.sections[-1]
    tam = 10 if n <= 3 else 9 if n <= 6 else 8
    t = doc.add_table(rows=1, cols=n)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    for i, c in enumerate(enc):
        cel = t.rows[0].cells[i]
        sombrear(cel, "0B3C49")
        p = cel.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        inline(p, c, True, False, tam, RGBColor(0xFF, 0xFF, 0xFF))
    repetir_encabezado(t.rows[0])
    for k, f in enumerate(cuerpo):
        vals = celdas(f)
        vals += [""] * (n - len(vals))
        fila = t.add_row()
        no_partir_fila(fila)
        for i in range(n):
            cel = fila.cells[i]
            if k % 2 == 1:
                sombrear(cel, "EEF4F3")
            p = cel.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            inline(p, vals[i], False, False, tam)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    if horizontal:
        sec = doc.add_section(WD_SECTION.NEW_PAGE)
        configurar_seccion(sec, False)


def imagen(alt, ruta):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    archivo = (BASE / ruta).resolve()
    sec = doc.sections[-1]
    ancho = min(ancho_util(sec), Cm(16))
    p.add_run().add_picture(str(archivo), width=ancho)
    p.paragraph_format.keep_with_next = True
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    inline(c, alt, False, True, 10)


# ---------- Recorrido del Markdown ----------
lineas = MD.read_text(encoding="utf-8").split("\n")
i = 0
en_biblio = False
contador_fig = 0
while i < len(lineas):
    ln = lineas[i]
    if not ln.strip():
        i += 1
        continue
    # Encabezados
    m = re.match(r"^(#{1,6}) (.+)$", ln)
    if m:
        nivel, titulo = len(m.group(1)), m.group(2).strip()
        if nivel == 1:
            p = doc.add_paragraph(style="Title")
            inline(p, titulo, True, False, 20, COLOR_ENC)
        elif titulo == "Contenido":
            p = doc.add_paragraph()
            inline(p, "Contenido", True, False, 16, COLOR_ENC)
            p.paragraph_format.space_before = Pt(18)
            tocp = doc.add_paragraph()
            campo(tocp, 'TOC \\o "1-3" \\h \\z \\u', "Actualice el campo (clic derecho, Actualizar campo) para ver la tabla de contenido.")
            # se omite la lista manual que sigue
            i += 1
            while i < len(lineas) and (not lineas[i].strip() or re.match(r"^\d+\. \[", lineas[i])):
                i += 1
            continue
        else:
            en_biblio = titulo == "Bibliografía"
            doc.add_heading(re.sub(r"[*`]", "", titulo), level=min(nivel - 1, 4))
        i += 1
        continue
    # Imagen
    m = re.match(r"^!\[(.*?)\]\((.+?)\)$", ln.strip())
    if m:
        contador_fig += 1
        imagen(f"Figura {contador_fig}. {m.group(1)}", m.group(2))
        i += 1
        continue
    # Tabla
    if ln.startswith("|") and i + 1 < len(lineas) and re.match(r"^\|[ :\-|]+\|\s*$", lineas[i + 1]):
        j = i
        while j < len(lineas) and lineas[j].startswith("|"):
            j += 1
        tabla(lineas[i:j])
        i = j
        continue
    # Cita
    if ln.startswith(">"):
        partes = []
        while i < len(lineas) and lineas[i].startswith(">"):
            partes.append(lineas[i].lstrip("> ").strip())
            i += 1
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.8)
        inline(p, " ".join(partes), False, True, 11)
        continue
    # Lista con viñetas
    if re.match(r"^- ", ln):
        while i < len(lineas) and re.match(r"^- ", lineas[i]):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(3)
            inline(p, lineas[i][2:])
            i += 1
        continue
    # Lista numerada (numeración manual para que no continúe entre listas)
    if re.match(r"^\d+\. ", ln):
        while i < len(lineas) and re.match(r"^\d+\. ", lineas[i]):
            num, resto = re.match(r"^(\d+)\. (.*)$", lineas[i]).groups()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            p.paragraph_format.space_after = Pt(3)
            texto(p, f"{num}. ")
            inline(p, resto)
            i += 1
        continue
    # Párrafo (líneas consecutivas se unen)
    partes = []
    while i < len(lineas) and lineas[i].strip() and not re.match(r"^(#{1,6} |\||> |- |\d+\. |!\[)", lineas[i]):
        partes.append(lineas[i].strip())
        i += 1
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if not en_biblio else WD_ALIGN_PARAGRAPH.LEFT
    if en_biblio and len(partes) == 1 and re.match(r"^[A-ZÁÉÍÓÚ]", partes[0]) and "(" in partes[0][:200] and not partes[0].startswith("Todas las referencias"):
        p.paragraph_format.left_indent = Cm(1.27)
        p.paragraph_format.first_line_indent = Cm(-1.27)
    if len(partes) > 1 and partes[0].startswith("**") and partes[0].endswith("**"):
        for k, parte in enumerate(partes):
            if k:
                p.add_run().add_break()
            inline(p, parte)
    else:
        inline(p, " ".join(partes))

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.core_properties.title = "Informe de avance de la Guía de Prácticas #01: Entrega 01"
doc.core_properties.subject = "Seguridad Informática UEA-L-UFPTI-015"
doc.core_properties.author = "Grefa Calapucha, Gutierres Arrobo y Toala Columba"
doc.save(OUT)
print("escrito", OUT)
