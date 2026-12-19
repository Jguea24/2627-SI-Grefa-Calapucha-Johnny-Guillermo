# Entrega 1: Fundamentos y riesgos

[← README principal](../../README.md) · [Guía oficial (PDF)](../../guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf) · [Entrega 2 →](../entrega-2-seguridad-web/README.md)

| Campo | Valor |
|---|---|
| Estado | 🔄 En desarrollo. Secciones 1, 2 y 3 desarrolladas en borrador, con sus evidencias. Faltan el informe en formato UEA (Word y PDF), la presentación y el guion del video. |
| Caso de estudio | **Gobernación de Napo (caso de estudio institucional)**: entidad pública real de la provincia de Napo, Ecuador. Solo información pública; el entorno técnico es una réplica simulada. |
| Actividades de la guía | 1, 2 y 3 |
| Semanas (propuesta) | 1 a 6 |
| Resultados de aprendizaje | Describir los conceptos, objetivos, modelos, estándares y componentes de la seguridad informática. Evaluar amenazas y riesgos. |

## Alcance: secciones de la guía

### Actividad 1: Caracterización del entorno organizacional y activos de información

| Subpunto | Qué hay que hacer |
|---|---|
| 1.1 | Elegir la organización, ficticia o realista. Si es real, el análisis técnico se hace sobre una réplica simulada (ver las reglas éticas del README principal). |
| 1.2 | Describir el contexto: nombre, actividad principal, número de usuarios, áreas, servicios tecnológicos, sistemas de información, conectividad y necesidades de protección. |
| 1.3 | Identificar los activos de información: equipos, servidores, bases de datos, aplicaciones web, autenticación, información sensible, redes, móviles y nube. |
| 1.4 | Clasificar los activos según confidencialidad, integridad y disponibilidad. |
| 1.5 | Elaborar el diagrama general del entorno tecnológico. |

### Actividad 2: Fundamentos, modelos y estándares de seguridad informática

| Subpunto | Qué hay que hacer |
|---|---|
| 2.1 | Aplicar al caso los conceptos básicos: confidencialidad, integridad, disponibilidad, autenticación, autorización, trazabilidad, no repudio y continuidad. |
| 2.2 | Relacionar el caso con ISO/IEC 27001, ISO/IEC 27002, el Marco de Ciberseguridad NIST, la gestión de riesgos y las políticas internas. |
| 2.3 | Identificar las medidas de seguridad físicas y lógicas aplicables. |
| 2.4 | Elaborar la tabla activo, amenaza, vulnerabilidad, impacto y control recomendado. |

### Actividad 3: Gestión del riesgo, amenazas y vulnerabilidades

| Subpunto | Qué hay que hacer |
|---|---|
| 3.1 | Identificar amenazas internas y externas. |
| 3.2 | Caracterizar los perfiles de posibles atacantes. |
| 3.3 | Elaborar la matriz de riesgos: activo, amenaza, vulnerabilidad, probabilidad, impacto, nivel de riesgo y tratamiento. |
| 3.4 | Priorizar los riesgos y justificar si requieren atención inmediata o controles preventivos, correctivos o de monitoreo. |

## Qué va en cada carpeta

| Carpeta | Contenido |
|---|---|
| [documento/](documento/) | Informe de avance en formato UEA. Su Introducción reúne la fundamentación teórica, los antecedentes y la justificación de todo el proyecto. |
| [presentacion/](presentacion/) | Diapositivas de apoyo: la organización, sus activos, los estándares aplicados y la matriz de riesgos. |
| [guion-video/](guion-video/) | Guion cronometrado. Cubre los puntos de la actividad 9.2 que corresponden a este bloque: escenario, activos y matriz de riesgos. Duración por definir. |
| [evidencias/](evidencias/) | Diagramas y matrices de la tabla siguiente. |

## Evidencias esperadas

| Subpunto | Evidencia | Archivos |
|---|---|---|
| 1.3 y 1.4 | Inventario de activos ACT-01 a ACT-25 con origen del dato, cobertura de las 9 categorías y clasificación CID justificada | ✅ [A1.4-inventario-activos.xlsx](evidencias/A1.4-inventario-activos.xlsx) |
| 1.2 a 1.4 | Registro de procedencia de datos: datos públicos con fuente, datos generados con razón de plausibilidad y reglas de generación | ✅ [05_registro_procedencia_datos.md](evidencias/05_registro_procedencia_datos.md) |
| 1.5 | Diagrama de la situación inicial, con los controles que no existen marcados | ✅ [03_diagrama_general_entorno_inicial.md](evidencias/03_diagrama_general_entorno_inicial.md) (Mermaid) y [.drawio](evidencias/03_diagrama_general_entorno_inicial.drawio) (editable) |
| 1.5 | Diagrama del entorno con los controles propuestos (archivo fuente y PNG) | ✅ [A1.5-diagrama-entorno.drawio](evidencias/A1.5-diagrama-entorno.drawio) (editable en diagrams.net), [.svg](evidencias/A1.5-diagrama-entorno.svg) y [.png](evidencias/A1.5-diagrama-entorno.png) |
| 2.4 | Tabla relacional activo → amenaza → vulnerabilidad → impacto → control (ISO/IEC 27002 y CIS v8) → NIST CSF 2.0 → origen | ✅ [A2.4-tabla-activo-control.xlsx](evidencias/A2.4-tabla-activo-control.xlsx) |
| 3.3 y 3.4 | Matriz de riesgos 5×5 (Crítico 16 a 25, Alto 10 a 15, Moderado 5 a 9, Bajo 1 a 4) con tratamiento, plazo y origen; mapa de calor; priorización por criterios; hoja de ruta de 0–30 días, 1–3 meses y 3–6 meses; y plan de tratamiento con riesgo residual estimado | ✅ [A3.3-matriz-riesgos.xlsx](evidencias/A3.3-matriz-riesgos.xlsx) |

Los subpuntos 2.1, 2.2, 2.3, 3.1 y 3.2 se desarrollan como texto dentro del informe. El documento añade el apartado 2.5, *Justificación de controles prioritarios*, para los riesgos críticos R01 a R06.

## Avance

- [documento/desarrollo-secciones-1-3.md](documento/desarrollo-secciones-1-3.md): desarrollo de los subpuntos 1.1 a 3.4, con la convención de etiquetas de datos (🟢 público verificado, 🟣 generado, 🟢🟣 mixto, ⚪ juicio del analista), las fuentes oficiales y las referencias en APA 7. Es la base del apartado *Desarrollo* del informe.
- Las tablas de las hojas de cálculo salen de ese documento, que es la fuente única: si cambia, hay que regenerar las evidencias. Las columnas calculadas (criticidad CID, nivel de riesgo, mapa de calor) usan fórmulas y se recalculan al editar las valoraciones.
- Los activos se identifican como ACT-01 a ACT-25 en el documento, el diagrama y las hojas de cálculo. El origen de cada dato está en [evidencias/05_registro_procedencia_datos.md](evidencias/05_registro_procedencia_datos.md).
- La sección 2 relaciona el caso con las cláusulas de ISO/IEC 27001:2022, los controles de ISO/IEC 27002:2022, las subcategorías de NIST CSF 2.0 y las salvaguardas de CIS Controls v8 IG1. Los números se verificaron el 19 de diciembre de 2026: CSF contra el texto oficial (NIST CSWP 29), CIS contra la tabla oficial de grupos de implementación y los controles ISO contra el listado público de los 93 controles. Las salvaguardas que caen fuera del IG1 se marcan con su grupo.
- La sección 3 enlaza las 12 amenazas (T01 a T12) y los 7 perfiles con los 19 riesgos de la matriz; cada riesgo cita el código G de su vulnerabilidad en el registro, el código M de sus medidas (2.3), su opción de tratamiento (mitigar, transferir, aceptar o evitar), su plazo y su origen. Con la escala pedida hay 3 críticos (R01, R02 y R06), 11 altos, 4 moderados y 1 bajo; R03, R04 y R05 quedan en nivel 15 (alto) y se priorizan en 1–3 meses por su impacto catastrófico sobre personas. El plan de tratamiento estima el riesgo residual: sin críticos, con 3 altos (R03, R04 y R05) que requieren aceptación formal y monitoreo.
- Restricciones aplicadas: trabajo exclusivamente documental, sin pruebas sobre sistemas reales, sin credenciales, datos personales ni información reservada.

## Qué aporta a las siguientes entregas

- El **inventario de activos** y la **matriz de riesgos** son la base del resto del trabajo. Las entregas 2, 3 y 4 añaden a esa matriz los riesgos y controles de su bloque, y la versión consolidada entra en la propuesta final (actividad 8.2).
- El **diagrama del entorno (1.5)** es el punto de partida del diagrama final de la solución (8.3).

## Lista de control

- [x] Organización definida.
- [x] Subpuntos 1.1 a 3.4 desarrollados (borrador en Markdown).
- [x] Evidencias de la tabla anterior guardadas en `evidencias/`.
- [x] Citas de no más de 5 años y bibliografía en APA 7 (en el borrador).
- [ ] Informe de avance en formato UEA (Introducción, Desarrollo, Resultados, Conclusiones, Bibliografía y Anexos), en Word y PDF.
- [ ] Diapositivas y guion del video listos.
