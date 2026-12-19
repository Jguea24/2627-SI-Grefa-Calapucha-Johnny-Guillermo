// Genera presentacion/PRESENTACION_01.pptx a partir de los datos del informe y del guion.
// Uso (desde esta carpeta):  npm install pptxgenjs  y luego  node generar_presentacion.js
// Variable opcional PPTX_SKILL_DIR: carpeta del skill "pptx" que contiene scripts/apply_theme.js
// (escribe los colores del tema en el archivo; sin ese paso, PowerPoint usa su paleta por defecto).
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const SKILL = process.env.PPTX_SKILL_DIR || "";
const applyTheme = SKILL ? require(SKILL + "/scripts/apply_theme.js").applyTheme : null;

const ROOT = path.resolve(__dirname, "..");
const OUT = ROOT + "/presentacion/PRESENTACION_01.pptx";
const IMG = ROOT + "/evidencias/A1.5-diagrama-entorno.png";

const THEME = {
  name: "Gobernacion de Napo - Entrega 01",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2A2F", lt1: "FFFFFF", dk2: "0B3C49", lt2: "EEF4F3",
    accent1: "0B7A75", accent2: "F2A541", accent3: "C0392B",
    accent4: "7B4BB7", accent5: "2E8B57", accent6: "E67E22",
    hlink: "0B7A75", folHlink: "7B4BB7",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 pulgadas
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Entrega 01: gestión de riesgos, caso Gobernación de Napo";
pres.subject = "Seguridad Informática UEA-L-UFPTI-015, Guía de Prácticas #01";
const C = pres.SchemeColor;

// ---------- Notas del orador: texto a decir de cada lámina, tomado del guion ----------
const guion = fs.readFileSync(ROOT + "/guion-video/GUION_VIDEO_01.md", "utf8");
const textos = [...guion.matchAll(/\*\*Texto a decir\*\* \| «(.*?)» \|/gs)].map((m) => m[1]);
if (textos.length !== 10) throw new Error("El guion debe tener 10 textos, hay " + textos.length);

// ---------- Layouts ----------
const FOOT = "Entrega 01 · Caso Gobernación de Napo · Los datos supuestos están marcados como generados";
pres.defineSlideMaster({
  title: "PORTADA",
  background: { color: C.text2 },
  objects: [],
});
pres.defineSlideMaster({
  title: "CONTENIDO",
  background: { color: C.background2 },
  margin: [0.5, 0.5, 0.5, 0.5],
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.75, fontSize: 30, bold: true, color: C.text2, fontFace: "Cambria", valign: "middle", align: "left", margin: 0 }, text: "" } },
    { text: { text: FOOT, options: { x: 0.5, y: 5.25, w: 8.3, h: 0.25, fontSize: 10, color: C.text1, margin: 0, isTextBox: true } } },
  ],
  slideNumber: { x: 9.0, y: 5.25, w: 0.5, h: 0.25, fontSize: 10, color: C.text1, align: "right" },
});
pres.defineSlideMaster({
  title: "OSCURO",
  background: { color: C.text2 },
  margin: [0.5, 0.5, 0.5, 0.5],
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.75, fontSize: 30, bold: true, color: C.background1, fontFace: "Cambria", valign: "middle", align: "left", margin: 0 }, text: "" } },
    { text: { text: FOOT, options: { x: 0.5, y: 5.25, w: 8.3, h: 0.25, fontSize: 10, color: C.background2, margin: 0, isTextBox: true } } },
  ],
  slideNumber: { x: 9.0, y: 5.25, w: 0.5, h: 0.25, fontSize: 10, color: C.background2, align: "right" },
});
pres.addSection({ title: "Video Entrega 01" });

// ---------- Ayudas ----------
const KIND = { pub: ["Público verificado", C.accent5], gen: ["Generado", C.accent4], jui: ["Juicio del analista", null] };
function dot(s, x, y, kind, d = 0.2, name = "punto") {
  if (kind === "mix") {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: C.accent5 }, line: { color: C.accent5, width: 0.5 }, objectName: name + " verde" });
    s.addShape(pres.shapes.OVAL, { x: x + d * 0.55, y, w: d, h: d, fill: { color: C.accent4 }, line: { color: C.background1, width: 0.75 }, objectName: name + " morado" });
  } else if (kind === "jui") {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: C.background1 }, line: { color: C.text1, width: 1.5 }, objectName: name + " blanco" });
  } else {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: KIND[kind][1] }, line: { color: KIND[kind][1], width: 0.5 }, objectName: name });
  }
}
function tag(s, x, y, w, kind, text, onDark = false) {
  dot(s, x, y + 0.03, kind, 0.18, "etiqueta");
  const off = kind === "mix" ? 0.4 : 0.26;
  s.addText(text, { x: x + off, y, w: w - off, h: 0.24, fontSize: 11, color: onDark ? C.background1 : C.text1, margin: 0, valign: "middle", isTextBox: true });
}
function card(s, x, y, w, h, name, fillColor = C.background1) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fillColor }, line: { color: fillColor, width: 0.5 }, objectName: name });
}
function T(s, text, o) { s.addText(text, { margin: 0, isTextBox: true, fontFace: undefined, ...o }); }
function content(n, title) {
  const s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Video Entrega 01" });
  s.addText(title, { placeholder: "title" });
  if (n) s.addNotes(textos[n - 1]);
  return s;
}

// =============== 1. Portada ===============
{
  const s = pres.addSlide({ masterName: "PORTADA", sectionTitle: "Video Entrega 01" });
  s.addNotes(textos[0]);
  T(s, "SEGURIDAD INFORMÁTICA · UEA-L-UFPTI-015", { x: 0.7, y: 0.6, w: 8.6, h: 0.3, fontSize: 13, color: C.accent2, bold: true, charSpacing: 2 });
  T(s, "Gestión de riesgos de seguridad de la información", { x: 0.7, y: 1.0, w: 8.6, h: 1.3, fontSize: 38, bold: true, color: C.background1, fontFace: "Cambria", valign: "top" });
  T(s, "Caso: Gobernación de Napo (caso de estudio institucional)", { x: 0.7, y: 2.35, w: 8.6, h: 0.4, fontSize: 20, color: C.accent2, valign: "middle" });
  T(s, "Entrega 01 · Guía de Prácticas #01 · Análisis documental", { x: 0.7, y: 2.8, w: 8.6, h: 0.3, fontSize: 16, color: C.background2 });
  T(s, [
    { text: "Grefa Calapucha Johnny Guillermo", options: { breakLine: true } },
    { text: "Gutierres Arrobo Maria Fernanda", options: { breakLine: true } },
    { text: "Toala Columba Estefany Gabriela" },
  ], { x: 0.7, y: 3.3, w: 8.6, h: 0.8, fontSize: 15, bold: true, color: C.background1, valign: "top" });
  T(s, "Ingeniería en Tecnología de Información  ·  Docente: Fernandez Sanchez Edwin Gustavo  ·  Periodo 2026 - 2027", { x: 0.7, y: 4.2, w: 8.6, h: 0.3, fontSize: 13, color: C.background2 });
  // Leyenda de etiquetas
  const ly = 4.85;
  const items = [["pub", "Público verificado"], ["gen", "Generado"], ["mix", "Mixto"], ["jui", "Juicio del analista"]];
  let x = 0.7;
  for (const [k, t] of items) {
    tag(s, x, ly, 2.1, k, t, true);
    x += k === "jui" ? 2.1 : 1.9;
  }
}

// =============== 2. El caso ===============
{
  const s = content(2, "El caso: Gobernación de Napo");
  const cards = [
    ["65", "servidores públicos en 2025"],
    ["5 + 20", "cantones y parroquias rurales"],
    ["1", "puesto de analista de TI"],
  ];
  cards.forEach(([big, lab], i) => {
    const x = 0.5 + i * 3.05;
    card(s, x, 1.3, 2.9, 2.0, "tarjeta " + (i + 1));
    T(s, big, { x: x + 0.2, y: 1.45, w: 2.5, h: 1.0, fontSize: 54, bold: true, color: C.accent1, fontFace: "Cambria", valign: "middle" });
    T(s, lab, { x: x + 0.2, y: 2.4, w: 2.5, h: 0.55, fontSize: 16, color: C.text1, valign: "top" });
    tag(s, x + 0.2, 3.0, 2.5, "pub", "Público verificado");
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 3.5, w: 9, h: 1.15, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2, width: 0.5 }, objectName: "banda del caso" });
  T(s, [
    { text: "Entidad pública de la Función Ejecutiva. En 2025 otorgó 166 medidas administrativas de protección.", options: { breakLine: true } },
    { text: "Datos sensibles de ciudadanos y poco personal técnico: por eso importa el análisis.", options: { bold: true, color: C.accent2 } },
  ], { x: 0.75, y: 3.6, w: 8.5, h: 0.95, fontSize: 16, color: C.background1, valign: "middle", paraSpaceAfter: 6 });
  T(s, "Fuente: GPN (2026a, 2026b, 2026c), documentos oficiales de la Gobernación.", { x: 0.5, y: 4.8, w: 9, h: 0.25, fontSize: 10, color: C.text1 });
}

// =============== 3. Activos y CID ===============
{
  const s = content(3, "25 activos de información, 4 críticos");
  card(s, 0.5, 1.25, 5.0, 3.8, "panel del gráfico");
  s.addChart(pres.charts.BAR, [{ name: "Activos", labels: ["Crítico", "Alto", "Medio", "Bajo"], values: [4, 15, 5, 1] }], {
    x: 0.6, y: 1.35, w: 4.8, h: 3.6, barDir: "col", chartColors: [HEX.accent3, HEX.accent6, HEX.accent2, HEX.accent5],
    showTitle: true, title: "Clasificación CID de los 25 activos", titleFontSize: 14, titleColor: HEX.dk1, titleFontFace: "+mn-lt",
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 14, dataLabelFontBold: true, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt",
    catAxisLabelColor: HEX.dk1, catAxisLabelFontSize: 13, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
    valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, valAxisMaxVal: 18, valAxisMinVal: 0,
  });
  T(s, "Activos críticos", { x: 5.8, y: 1.3, w: 3.7, h: 0.35, fontSize: 18, bold: true, color: C.text2, fontFace: "Cambria" });
  const crit = [["ACT-04", "Servidor de directorio y archivos"], ["ACT-07", "Base de datos de atenciones"], ["ACT-12", "Directorio de cuentas"], ["ACT-14", "Expedientes de protección"]];
  crit.forEach(([id, nom], i) => {
    const y = 1.75 + i * 0.68;
    card(s, 5.8, y, 3.7, 0.58, "activo crítico " + id);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.9, y: y + 0.1, w: 0.85, h: 0.38, rectRadius: 0.06, fill: { color: C.accent3 }, line: { color: C.accent3, width: 0.5 }, objectName: "código " + id });
    T(s, id, { x: 5.9, y: y + 0.1, w: 0.85, h: 0.38, fontSize: 12, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(s, nom, { x: 6.85, y: y, w: 2.6, h: 0.58, fontSize: 13, color: C.text1, valign: "middle" });
  });
  tag(s, 5.8, 4.55, 3.7, "jui", "Clasificación: juicio del analista");
  T(s, "6 públicos, 9 mixtos y 10 generados, en 9 categorías", { x: 5.8, y: 4.82, w: 3.7, h: 0.22, fontSize: 10, color: C.text1 });
}

// =============== 4. Entorno ===============
{
  const s = content(4, "Entorno tecnológico: réplica simulada");
  s.addImage({ path: IMG, x: 0.5, y: 1.25, w: 5.4, h: 3.78, altText: "Diagrama general del entorno tecnológico de la Gobernación de Napo: réplica simulada con usuarios, red LAN, Wi-Fi, servidores, base de datos, aplicación web e internet." });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.15, y: 1.25, w: 3.35, h: 0.75, rectRadius: 0.08, fill: { color: C.accent4 }, line: { color: C.accent4, width: 0.5 }, objectName: "aviso réplica" });
  T(s, "RÉPLICA SIMULADA: no es la red real", { x: 6.3, y: 1.25, w: 3.05, h: 0.75, fontSize: 16, bold: true, color: C.background1, valign: "middle" });
  const pts = [
    ["pub", "Público: el contexto de la institución"],
    ["gen", "Supuesto: red, servidores, correo y directorio"],
    ["jui", "Sin escaneos ni pruebas a sistemas reales"],
  ];
  pts.forEach(([k, t], i) => {
    const y = 2.2 + i * 0.95;
    card(s, 6.15, y, 3.35, 0.8, "punto " + (i + 1));
    dot(s, 6.3, y + 0.3, k, 0.22, "marca " + (i + 1));
    T(s, t, { x: 6.65, y: y, w: 2.75, h: 0.8, fontSize: 14, color: C.text1, valign: "middle" });
  });
}

// =============== 5. Etiquetado y método ===============
{
  const s = content(5, "Etiquetado de datos y método");
  const labs = [
    ["pub", "Público verificado", "Fuente oficial y comprobable"],
    ["gen", "Generado", "Ficticio, creado para el ejercicio"],
    ["mix", "Mixto", "Dato público más elementos generados"],
    ["jui", "Juicio del analista", "Interpretación o estimación propia"],
  ];
  labs.forEach(([k, n, d], i) => {
    const x = 0.5 + i * 2.3;
    card(s, x, 1.25, 2.15, 1.55, "etiqueta " + n);
    dot(s, x + 0.2, 1.4, k, 0.32, "símbolo " + n);
    T(s, n, { x: x + 0.2, y: 1.85, w: 1.8, h: 0.35, fontSize: 15, bold: true, color: C.text2 });
    T(s, d, { x: x + 0.2, y: 2.2, w: 1.8, h: 0.5, fontSize: 12, color: C.text1, valign: "top" });
  });
  const steps = ["Inventario de activos", "Amenazas y vulnerabilidades", "Probabilidad × Impacto", "Tratamiento y plazo"];
  steps.forEach((t, i) => {
    const x = 0.5 + i * 2.3;
    s.addShape(pres.shapes.RIGHT_ARROW, { x, y: 3.1, w: 2.15, h: 1.0, fill: { color: C.accent1 }, line: { color: C.accent1, width: 0.5 }, objectName: "paso " + (i + 1) });
    T(s, (i + 1) + ". " + t, { x: x + 0.15, y: 3.1, w: 1.65, h: 1.0, fontSize: 13, bold: true, color: C.background1, valign: "middle" });
  });
  T(s, "29 datos públicos y 27 generados, cada uno con su registro de procedencia", { x: 0.5, y: 4.4, w: 9, h: 0.5, fontSize: 18, bold: true, color: C.text2, align: "center", valign: "middle" });
}

// =============== 6. Matriz y mapa de calor ===============
{
  const s = content(6, "Matriz de riesgos 5×5 y mapa de calor");
  const riesgos = { R01: [4, 5], R02: [4, 5], R03: [3, 5], R04: [3, 5], R05: [3, 5], R06: [4, 4], R07: [3, 4], R08: [3, 4], R09: [3, 4], R10: [3, 4], R11: [4, 3], R12: [4, 3], R13: [3, 4], R14: [2, 5], R15: [3, 3], R16: [3, 2], R17: [2, 3], R18: [2, 3], R19: [2, 1] };
  const gx = 1.1, gy = 1.3, cw = 0.95, ch = 0.66;
  const zona = (n) => (n >= 16 ? [C.accent3, C.background1] : n >= 10 ? [C.accent6, C.background1] : n >= 5 ? [C.accent2, C.text1] : [C.accent5, C.background1]);
  for (let pi = 0; pi < 5; pi++) {
    const P = 5 - pi;
    T(s, String(P), { x: gx - 0.3, y: gy + pi * ch, w: 0.25, h: ch, fontSize: 13, bold: true, color: C.text1, align: "center", valign: "middle" });
    for (let I = 1; I <= 5; I++) {
      const [bg, fg] = zona(P * I);
      const ids = Object.entries(riesgos).filter(([, v]) => v[0] === P && v[1] === I).map(([k]) => k);
      const x = gx + (I - 1) * cw, y = gy + pi * ch;
      const hot = ids.includes("R01");
      s.addShape(pres.shapes.RECTANGLE, { x, y, w: cw, h: ch, fill: { color: bg }, line: { color: hot ? C.text1 : C.background2, width: hot ? 3 : 1.5 }, objectName: `celda P${P} I${I}` });
      if (ids.length) {
        const filas = [];
        for (let k = 0; k < ids.length; k += 3) filas.push(ids.slice(k, k + 3).join(" "));
        T(s, filas.join("\n"), { x, y, w: cw, h: ch, fontSize: 11, bold: true, color: fg, align: "center", valign: "middle" });
      }
    }
  }
  for (let I = 1; I <= 5; I++) T(s, String(I), { x: gx + (I - 1) * cw, y: gy + 5 * ch + 0.02, w: cw, h: 0.25, fontSize: 13, bold: true, color: C.text1, align: "center", valign: "middle" });
  T(s, "Impacto", { x: gx, y: gy + 5 * ch + 0.27, w: 5 * cw, h: 0.25, fontSize: 13, color: C.text1, align: "center", valign: "middle" });
  T(s, "Probabilidad", { x: -0.35, y: gy + 2.5 * ch - 0.15, w: 1.4, h: 0.3, fontSize: 13, color: C.text1, align: "center", valign: "middle", rotate: 270 });
  const tiles = [["3", "Crítico", C.accent3, C.background1], ["11", "Alto", C.accent6, C.background1], ["4", "Moderado", C.accent2, C.text1], ["1", "Bajo", C.accent5, C.background1]];
  tiles.forEach(([n, l, bg, fg], i) => {
    const x = 6.3 + (i % 2) * 1.65, y = 1.3 + Math.floor(i / 2) * 1.4;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 1.5, h: 1.25, rectRadius: 0.08, fill: { color: bg }, line: { color: bg, width: 0.5 }, objectName: "total " + l });
    T(s, n, { x, y: y + 0.08, w: 1.5, h: 0.7, fontSize: 40, bold: true, color: fg, align: "center", valign: "middle", fontFace: "Cambria" });
    T(s, l, { x, y: y + 0.8, w: 1.5, h: 0.35, fontSize: 14, bold: true, color: fg, align: "center", valign: "middle" });
  });
  T(s, "19 riesgos · Nivel = P × I", { x: 6.3, y: 4.15, w: 3.15, h: 0.3, fontSize: 14, bold: true, color: C.text2 });
  T(s, "En la esquina superior: R01 y R02, nivel 20", { x: 6.3, y: 4.45, w: 3.15, h: 0.3, fontSize: 12, color: C.text1 });
  tag(s, 6.3, 4.8, 3.2, "jui", "P e I: juicio del analista");
}

// =============== 7. R01 ===============
{
  const s = content(7, "R01: robo de credenciales por phishing");
  const bloques = [
    ["Activos afectados", "ACT-12 Directorio de cuentas\nACT-25 Correo electrónico", "gen"],
    ["Amenaza", "Robo de credenciales por phishing", "jui"],
    ["Vulnerabilidad", "Acceso solo con contraseña y baja concienciación", "gen"],
    ["Nivel", "20 · Crítico  (P4 × I5)", "jui"],
  ];
  bloques.forEach(([h, t, k], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.25 + Math.floor(i / 2) * 1.3;
    card(s, x, y, 4.4, 1.15, "bloque " + h);
    T(s, h.toUpperCase(), { x: x + 0.2, y: y + 0.1, w: 3.6, h: 0.25, fontSize: 11, bold: true, color: C.accent1 });
    dot(s, x + 4.05, y + 0.12, k, 0.2, "marca " + h);
    T(s, t, { x: x + 0.2, y: y + 0.4, w: 4.0, h: 0.65, fontSize: 15, bold: i === 3, color: i === 3 ? C.accent3 : C.text1, valign: "top" });
  });
  const pasos = ["Llega un correo falso", "Un funcionario hace clic y entrega su contraseña", "El atacante entra con una cuenta legítima"];
  pasos.forEach((t, i) => {
    const x = 0.5 + i * 3.1;
    s.addShape(pres.shapes.RIGHT_ARROW, { x, y: 3.95, w: 3.0, h: 1.0, fill: { color: i === 2 ? C.accent3 : C.accent1 }, line: { color: i === 2 ? C.accent3 : C.accent1, width: 0.5 }, objectName: "paso " + (i + 1) });
    T(s, t, { x: x + 0.2, y: 3.95, w: 2.25, h: 1.0, fontSize: 13, bold: true, color: C.background1, valign: "middle" });
  });
}

// =============== 8. Por qué es el mayor ===============
{
  const s = content(8, "Por qué R01 es el mayor riesgo");
  const eq = [["P", "4"], ["×", null], ["I", "5"], ["=", null], ["Nivel", "20"]];
  let x = 0.5;
  const anchos = [1.7, 0.6, 1.7, 0.6, 2.0];
  eq.forEach(([a, b], i) => {
    const w = anchos[i];
    if (b === null) {
      T(s, a, { x, y: 1.25, w, h: 1.2, fontSize: 40, bold: true, color: C.text2, align: "center", valign: "middle" });
    } else {
      const fill = a === "Nivel" ? C.accent3 : C.text2;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.25, w, h: 1.2, rectRadius: 0.08, fill: { color: fill }, line: { color: fill, width: 0.5 }, objectName: "valor " + a });
      T(s, b, { x, y: 1.28, w, h: 0.75, fontSize: 44, bold: true, color: C.background1, align: "center", valign: "middle", fontFace: "Cambria" });
      T(s, a === "P" ? "Probabilidad" : a === "I" ? "Impacto" : "Crítico", { x, y: 2.0, w, h: 0.35, fontSize: 14, color: C.background1, align: "center", valign: "middle" });
    }
    x += w + 0.0;
  });
  T(s, "Estimación del analista", { x: 7.45, y: 1.3, w: 2.05, h: 1.1, fontSize: 14, color: C.text1, italic: true, valign: "middle", align: "left" });
  const just = [
    ["Probabilidad 4", "El phishing llega a cualquier buzón varias veces al año y la réplica solo pide contraseña."],
    ["Impacto 5", "Una cuenta comprometida da acceso al correo y a los archivos, y permite suplantar a autoridades."],
  ];
  just.forEach(([h, t], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 2.7, 4.4, 1.5, "justificación " + h);
    T(s, h, { x: x + 0.2, y: 2.8, w: 4.0, h: 0.35, fontSize: 17, bold: true, color: C.accent1, fontFace: "Cambria" });
    T(s, t, { x: x + 0.2, y: 3.2, w: 4.0, h: 0.95, fontSize: 14, color: C.text1, valign: "top" });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 4.4, w: 9, h: 0.62, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2, width: 0.5 }, objectName: "cita ENISA" });
  dot(s, 0.7, 4.61, "pub", 0.2, "marca ENISA");
  T(s, "La ingeniería social figura entre las amenazas principales (ENISA, 2024).", { x: 1.05, y: 4.4, w: 8.3, h: 0.62, fontSize: 14, color: C.background1, valign: "middle" });
}

// =============== 9. Tratamiento ===============
{
  const s = content(9, "Tratamiento de R01: mitigar");
  const medidas = [
    ["M03", "Autenticación multifactor", "En correo, acceso remoto y cuentas administrativas. Una contraseña robada deja de bastar."],
    ["M07", "Filtrado de correo y alertas", "Alertas de inicios de sesión anómalos."],
    ["M08", "Concienciación antiphishing", "Complemento: reduce los clics, pero no evita el acceso por sí sola."],
  ];
  medidas.forEach(([cod, nom, d], i) => {
    const x = 0.5 + i * 3.05;
    card(s, x, 1.25, 2.9, 2.1, "medida " + cod);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.2, y: 1.4, w: 0.8, h: 0.4, rectRadius: 0.06, fill: { color: C.accent1 }, line: { color: C.accent1, width: 0.5 }, objectName: "código " + cod });
    T(s, cod, { x: x + 0.2, y: 1.4, w: 0.8, h: 0.4, fontSize: 14, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(s, nom, { x: x + 0.2, y: 1.88, w: 2.5, h: 0.65, fontSize: 16, bold: true, color: C.text2, fontFace: "Cambria", valign: "middle" });
    T(s, d, { x: x + 0.2, y: 2.6, w: 2.5, h: 0.7, fontSize: 12, color: C.text1, valign: "top" });
  });
  card(s, 0.5, 3.5, 5.5, 1.0, "controles de referencia");
  T(s, [
    { text: "ISO/IEC 27002: 5.17, 8.5, 6.3", options: { breakLine: true } },
    { text: "CIS v8: 6.3, 6.5, 14.2", options: { breakLine: true } },
    { text: "NIST CSF 2.0: PR.AA-03, PR.AT-01" },
  ], { x: 0.7, y: 3.5, w: 5.1, h: 1.0, fontSize: 14, color: C.text1, valign: "middle", paraSpaceAfter: 2 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.15, y: 3.5, w: 3.35, h: 1.0, rectRadius: 0.08, fill: { color: C.background1 }, line: { color: C.accent3, width: 1.5 }, objectName: "alternativas descartadas" });
  T(s, [
    { text: "Descartado", options: { bold: true, color: C.accent3, breakLine: true } },
    { text: "Solo capacitación, o una plataforma comercial de identidades" },
  ], { x: 6.3, y: 3.5, w: 3.05, h: 1.0, fontSize: 13, color: C.text1, valign: "middle", paraSpaceAfter: 2 });
  const chips = ["Plazo: 0 a 30 días", "Costo: Bajo", "Esfuerzo: Bajo"];
  chips.forEach((t, i) => {
    const x = 0.5 + i * 3.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 4.65, w: 2.9, h: 0.42, rectRadius: 0.2, fill: { color: C.accent2 }, line: { color: C.accent2, width: 0.5 }, objectName: "dato " + t });
    T(s, t, { x, y: 4.65, w: 2.9, h: 0.42, fontSize: 14, bold: true, color: C.text1, align: "center", valign: "middle" });
  });
}

// =============== 10. Residual y cierre ===============
{
  const s = pres.addSlide({ masterName: "OSCURO", sectionTitle: "Video Entrega 01" });
  s.addText("Riesgo residual y cierre", { placeholder: "title" });
  s.addNotes(textos[9]);
  const bx = [
    [0.5, "Antes", "P4 × I5 = 20", "Crítico", C.accent3, C.background1],
    [5.6, "Después", "P2 × I4 = 8", "Moderado", C.accent2, C.text1],
  ];
  bx.forEach(([x, a, v, c, bg, fg]) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.3, w: 3.9, h: 1.55, rectRadius: 0.1, fill: { color: bg }, line: { color: bg, width: 0.5 }, objectName: "estado " + a });
    T(s, a.toUpperCase(), { x: x + 0.25, y: 1.4, w: 3.4, h: 0.3, fontSize: 12, bold: true, color: fg, charSpacing: 2 });
    T(s, v, { x: x + 0.25, y: 1.7, w: 3.4, h: 0.65, fontSize: 32, bold: true, color: fg, fontFace: "Cambria", valign: "middle" });
    T(s, c, { x: x + 0.25, y: 2.35, w: 3.4, h: 0.4, fontSize: 18, bold: true, color: fg, valign: "middle" });
  });
  s.addShape(pres.shapes.RIGHT_ARROW, { x: 4.5, y: 1.75, w: 1.0, h: 0.65, fill: { color: C.background1 }, line: { color: C.background1, width: 0.5 }, objectName: "flecha" });
  T(s, "Estimación del analista, no una medición", { x: 0.5, y: 2.95, w: 9, h: 0.3, fontSize: 12, italic: true, color: C.background2 });
  const concl = ["Un riesgo crítico baja a moderado con medidas de bajo costo", "Todo es documental y verificable", "Siguiente: seguridad web, bases de datos y redes"];
  concl.forEach((t, i) => {
    const x = 0.5 + i * 3.05;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 3.4, w: 2.9, h: 1.0, rectRadius: 0.08, fill: { color: C.accent1 }, line: { color: C.accent1, width: 0.5 }, objectName: "conclusión " + (i + 1) });
    T(s, t, { x: x + 0.15, y: 3.4, w: 2.6, h: 1.0, fontSize: 14, color: C.background1, valign: "middle" });
  });
  T(s, [
    { text: "Gracias por su atención", options: { bold: true, color: C.accent2, fontSize: 16, breakLine: true } },
    { text: "eg.toalac@uea.edu.ec  ·  mf.gutierresa@uea.edu.ec  ·  jg.grefac@uea.edu.ec", options: { color: C.background1, fontSize: 14 } },
  ], { x: 0.5, y: 4.5, w: 9, h: 0.65, valign: "middle", paraSpaceAfter: 3 });
}

// =============== 11. Fuentes (sin narración) ===============
{
  const s = content(null, "Fuentes de las láminas");
  s.addNotes("Lámina de consulta, sin narración. Las referencias completas en APA 7 están en la bibliografía del informe (INFORME_AVANCE_01.md).");
  const refs = [
    ["Datos del caso", "Gobernación de la Provincia de Napo. (2026a). Distributivo de personal: junio 2026. (2026b). Formulario de rendición de cuentas 2025. (2026c). Informe narrativo de rendición de cuentas 2025."],
    ["Amenazas", "European Union Agency for Cybersecurity. (2024). ENISA threat landscape 2024."],
    ["Controles", "Center for Internet Security. (2021). CIS Critical Security Controls version 8. · National Institute of Standards and Technology. (2024). The NIST Cybersecurity Framework (CSF) 2.0 (CSWP 29). · ISO/IEC. (2022). ISO/IEC 27002:2022."],
    ["Guía y método", "Universidad Estatal Amazónica. (s. f.). Guía de prácticas #01. Los valores de probabilidad, impacto y clasificación son juicio del equipo."],
  ];
  refs.forEach(([h, d], i) => {
    const y = 1.25 + i * 0.95;
    card(s, 0.5, y, 9, 0.85, "fuente " + h);
    T(s, h, { x: 0.7, y, w: 1.9, h: 0.85, fontSize: 14, bold: true, color: C.accent1, valign: "middle" });
    T(s, d, { x: 2.65, y, w: 6.7, h: 0.85, fontSize: 12, color: C.text1, valign: "middle" });
  });
  T(s, "Referencias completas con enlaces: bibliografía del informe de avance.", { x: 0.5, y: 5.0, w: 9, h: 0.22, fontSize: 10, color: C.text1 });
}

(async () => {
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  await pres.writeFile({ fileName: OUT });
  if (applyTheme) await applyTheme(OUT, THEME);
  else console.warn("Aviso: sin PPTX_SKILL_DIR no se aplica el tema; los colores saldrán con la paleta por defecto.");
  console.log("OK", OUT);
})();
