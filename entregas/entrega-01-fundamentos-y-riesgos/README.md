# Entrega 01: Fundamentos y riesgos

[← README principal](../../README.md) · [Guía oficial (PDF)](../../guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf) · [Entrega 02 →](../entrega-02-seguridad-web/README.md)

| Campo | Valor |
|---|---|
| Estado | 🔄 En desarrollo. Informe, evidencias, guion, diapositivas y enlace del video listos. |
| Caso de estudio | **Gobernación de Napo (caso de estudio institucional)**: entidad pública real de la provincia de Napo, Ecuador. Solo información pública; el entorno técnico es una réplica simulada. |
| Integrantes | Grefa Calapucha Johnny Guillermo, Gutierres Arrobo Maria Fernanda y Toala Columba Estefany Gabriela |
| Docente | Fernandez Sanchez Edwin Gustavo |
| Carrera y periodo | Ingeniería en Tecnología de Información, 2026 - 2027 |
| Actividades de la guía | 1, 2 y 3 (semanas 1 a 6, propuesta) |
| Resultados de aprendizaje | Describir los conceptos, objetivos, modelos, estándares y componentes de la seguridad informática. Evaluar amenazas y riesgos. |

## Video de la entrega

| Dato | Valor |
|---|---|
| Enlace | [Ver el video de la entrega](https://ueaeduec.sharepoint.com/:v:/r/sites/ReunionesPersonales_ki7lyr/_layouts/15/stream.aspx?id=%2Fsites%2FReunionesPersonales_ki7lyr%2FDocumentos%20compartidos%2FClases%20reservado%2FRecordings%2FSI_PRACTICA_1_AVANCE-20261219_161404-Grabaci%C3%B3n%20de%20la%20reuni%C3%B3n.mp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D&share=cQoWvi3wN8WERZwiKS0MRJsFEgUC0NNrdLQ-XdVopFsVDRYB_g) |
| Duración prevista | 5 min 45 s (10 láminas narradas, de 30 a 35 s cada una) |
| Guion y diapositivas | [guion-video/GUION_VIDEO_01.md](guion-video/GUION_VIDEO_01.md) y [presentacion/PRESENTACION_01.pptx](presentacion/PRESENTACION_01.pptx) |
| Permisos | La guía pide que el enlace tenga los permisos de acceso habilitados. Compruébelo abriéndolo en una ventana de incógnito. |

## Cumplimiento de la rúbrica (10 puntos)

| N.º | Criterio | Puntos | Dónde se cumple | Estado |
|---|---|---|---|---|
| 1 | [Organización, activos y diagrama inicial](#1-organización-activos-y-diagrama-inicial-2-puntos) | 2 | Informe, sección 1; `A1.4`, `A1.5`, `03_diagrama…` y registro de procedencia | ✅ |
| 2 | [Fundamentos, estándares y controles](#2-fundamentos-estándares-y-controles-1-punto) | 1 | Informe, sección 2; `A2.4`; anexo B | ✅ |
| 3 | [Matriz y priorización de riesgos](#3-matriz-y-priorización-de-riesgos-3-puntos) | 3 | Informe, sección 3; `A3.3` | ✅ |
| 4 | [Informe y evidencias](#4-informe-y-evidencias-1-punto) | 1 | [INFORME_AVANCE_01.md](documento/INFORME_AVANCE_01.md) y [evidencias/](evidencias/) | ✅ |
| 5 | [Diapositivas y guion](#5-diapositivas-y-guion-1-punto) | 1 | [presentacion/](presentacion/) y [guion-video/](guion-video/) | ✅ |
| 6 | [Video](#6-video-1-punto) | 1 | Enlace en la sección *Video de la entrega* | ✅ |
| 7 | [Repositorio y organización](#7-repositorio-y-organización-1-punto) | 1 | Estructura de carpetas, [herramientas/](herramientas/) y este README | 🔄 Falta el commit |

## 1. Organización, activos y diagrama inicial (2 puntos)

Actividad 1 de la guía, subpuntos 1.1 a 1.5.

| Subpunto | Qué pide la guía | Dónde está |
|---|---|---|
| 1.1 y 1.2 | Elegir la organización y describir su contexto: actividad, usuarios, áreas, servicios, sistemas, conectividad y necesidades de protección. | Informe, sección 1.1 y 1.2. Los datos públicos y generados tienen su fuente en [05_registro_procedencia_datos.md](evidencias/05_registro_procedencia_datos.md). |
| 1.3 | Identificar los activos de información. | Informe, sección 1.3. [A1.4-inventario-activos.xlsx](evidencias/A1.4-inventario-activos.xlsx), hoja *Inventario*: 25 activos (ACT-01 a ACT-25) en 9 categorías, con origen del dato (6 públicos, 9 mixtos, 10 generados). |
| 1.4 | Clasificar los activos por confidencialidad, integridad y disponibilidad. | Informe, sección 1.4. Misma hoja de cálculo, hoja *Clasificación CID*, con fórmulas: 4 críticos, 15 altos, 5 medios y 1 bajo. |
| 1.5 | Diagrama general del entorno tecnológico. | Informe, sección 1.5. Situación inicial, sin controles: [03_diagrama_general_entorno_inicial.md](evidencias/03_diagrama_general_entorno_inicial.md) (Mermaid) y [.drawio](evidencias/03_diagrama_general_entorno_inicial.drawio). Entorno con controles propuestos: [A1.5-diagrama-entorno.png](evidencias/A1.5-diagrama-entorno.png), [.svg](evidencias/A1.5-diagrama-entorno.svg) y [.drawio](evidencias/A1.5-diagrama-entorno.drawio). |

El diagrama es una réplica simulada con fines académicos: la Gobernación no publica sus diagramas internos, y el propio diagrama lo declara en su pie.

## 2. Fundamentos, estándares y controles (1 punto)

Actividad 2 de la guía, subpuntos 2.1 a 2.4, más el apartado 2.5 que añade el documento.

| Subpunto | Qué pide la guía | Dónde está |
|---|---|---|
| 2.1 | Aplicar al caso los conceptos básicos (confidencialidad, integridad, disponibilidad, autenticación, autorización, trazabilidad, no repudio, continuidad). | Informe, sección 2.1: ocho conceptos con ejemplos del caso. |
| 2.2 | Relacionar el caso con ISO/IEC 27001, ISO/IEC 27002, NIST CSF, la gestión de riesgos y las políticas internas. | Informe, sección 2.2: cláusulas de ISO/IEC 27001:2022, controles de ISO/IEC 27002:2022, subcategorías de NIST CSF 2.0 y salvaguardas de CIS Controls v8 IG1. |
| 2.3 | Medidas de seguridad físicas y lógicas. | Informe, sección 2.3: diez medidas (M01 a M10) con costo, esfuerzo y controles asociados. |
| 2.4 | Tabla activo, amenaza, vulnerabilidad, impacto y control. | Informe, sección 2.4. [A2.4-tabla-activo-control.xlsx](evidencias/A2.4-tabla-activo-control.xlsx): 12 activos, con NIST CSF 2.0 y origen. |
| 2.5 | Justificación de los controles de los riesgos de mayor prioridad (R01 a R06). | Informe, sección 2.5: control elegido, alternativa descartada, costo y esfuerzo, y brecha que cierra. |

**Verificación de códigos.** Los identificadores se comprobaron el 19 de diciembre de 2026: NIST CSF 2.0 contra el texto oficial (NIST CSWP 29), CIS contra la tabla oficial de grupos de implementación y los controles ISO contra un listado público de los 93 controles, porque la norma es de pago. Las salvaguardas fuera del IG1 se marcan con su grupo. El detalle está en el anexo B del informe.

## 3. Matriz y priorización de riesgos (3 puntos)

Actividad 3 de la guía, subpuntos 3.1 a 3.4. Es el criterio de mayor peso.

| Subpunto | Qué pide la guía | Dónde está |
|---|---|---|
| 3.1 | Identificar amenazas internas y externas. | Informe, sección 3.1: 12 amenazas (T01 a T12) aplicadas al caso. |
| 3.2 | Caracterizar los perfiles de atacantes. | Informe, sección 3.2: 7 perfiles, con motivación, capacidad y riesgos asociados. |
| 3.3 | Matriz de riesgos con probabilidad, impacto, nivel y tratamiento. | Informe, sección 3.3. [A3.3-matriz-riesgos.xlsx](evidencias/A3.3-matriz-riesgos.xlsx), hoja *Matriz*: 19 riesgos con las 11 columnas pedidas (ID, activo, amenaza, vulnerabilidad, P, I, nivel, clasificación, tratamiento, plazo y origen), y hoja *Mapa de calor* 5×5 con los ID ubicados. |
| 3.4 | Priorizar y justificar la atención inmediata, preventiva, correctiva o de monitoreo. | Informe, sección 3.4. Hojas *Priorización* (nivel, impacto en la operación, costo y esfuerzo), *Hoja de ruta* (0–30 días, 1–3 meses, 3–6 meses y permanente) y *Plan de tratamiento* con riesgo residual. |

**Escala.** Nivel = probabilidad × impacto, ambos de 1 a 5. Crítico 16 a 25, Alto 10 a 15, Moderado 5 a 9, Bajo 1 a 4. **Resultado:** 3 críticos (R01, R02 y R06), 11 altos, 4 moderados y 1 bajo. R03, R04 y R05 quedan en nivel 15 (alto) y se priorizan en 1–3 meses por su impacto catastrófico sobre personas. **Tratamiento:** mitigar 17, transferir 1, aceptar 1 y evitar 0. **Riesgo residual estimado:** sin críticos y con 3 altos que requieren aceptación formal y monitoreo.

## 4. Informe y evidencias (1 punto)

| Elemento | Dónde está |
|---|---|
| Texto del informe en formato UEA (fuente del Word): datos informativos, introducción (fundamentación teórica, antecedentes y justificación), objetivos, desarrollo, resultados, conclusiones parciales, bibliografía en APA 7 y anexos | [documento/INFORME_AVANCE_01.md](documento/INFORME_AVANCE_01.md) |
| **Informe de avance en el formato oficial CPE-UEA (Word)** | [documento/INFORME_AVANCE_01.docx](documento/INFORME_AVANCE_01.docx) |
| [documento/INFORME_AVANCE_01.pdf](documento/INFORME_AVANCE_01.pdf) | Mismo informe en PDF, 43 páginas. Es la versión para cargar en la plataforma. |
| Evidencias: 3 hojas de cálculo, 3 formatos del diagrama final, 2 del inicial y el registro de procedencia | [evidencias/](evidencias/) |
| Scripts para regenerar las evidencias y el informe | [herramientas/](herramientas/) |
| Informe en Word y PDF | ✅ [INFORME_AVANCE_01.docx](documento/INFORME_AVANCE_01.docx) y [INFORME_AVANCE_01.pdf](documento/INFORME_AVANCE_01.pdf), en el formato oficial CPE-UEA |

- Citas de no más de 5 años y bibliografía en APA 7. Las referencias se verificaron en fuentes públicas el 19 de diciembre de 2026.
- El informe declara seis puntos pendientes de verificación (vigencia del organigrama, plataformas reales, medidas de protección, monto ejecutado, actualización del EGSI, y versión del EGSI y su alineación con ISO). Esa revisión corrigió un dato: el texto del Acuerdo MINTEL-MINTEL-2024-0003 no indica una «versión 3.0» del EGSI ni su alineación con ISO/IEC 27001, por lo que el informe ya no lo afirma.
- Las columnas calculadas (criticidad CID, nivel de riesgo, mapa de calor) usan fórmulas y se recalculan al editar las valoraciones.

## 5. Diapositivas y guion (1 punto)

| Elemento | Dónde está |
|---|---|
| Guion cronometrado de 5 min 45 s: tiempo de inicio y fin, qué se ve en pantalla y texto a decir, lámina por lámina | [guion-video/GUION_VIDEO_01.md](guion-video/GUION_VIDEO_01.md) |
| 11 diapositivas: 10 narradas más una de fuentes. El texto a decir de cada una está en sus notas del orador | [presentacion/PRESENTACION_01.pptx](presentacion/PRESENTACION_01.pptx) |

El video explica el caso, un solo riesgo prioritario (**R01, robo de credenciales por phishing**, nivel 20, Crítico) y su tratamiento (MFA, filtrado de correo y alertas, y concienciación; plazo de 0 a 30 días). R01 y R02 comparten el nivel 20; se eligió R01 por ocupar el primer lugar de la priorización y por su bajo costo y esfuerzo de tratamiento (juicio del analista ⚪).

## 6. Video (1 punto)

| Requisito | Estado |
|---|---|
| Duración de 5 a 7 minutos | ⏳ Video grabado; falta comprobar su duración (el guion está calculado para 5 min 45 s) |
| Explica el caso, un riesgo prioritario y su tratamiento | ✅ Cubierto por el guion |
| Enlace con permisos de acceso | ✅ [Ver el video de la entrega](https://ueaeduec.sharepoint.com/:v:/r/sites/ReunionesPersonales_ki7lyr/_layouts/15/stream.aspx?id=%2Fsites%2FReunionesPersonales_ki7lyr%2FDocumentos%20compartidos%2FClases%20reservado%2FRecordings%2FSI_PRACTICA_1_AVANCE-20261219_161404-Grabaci%C3%B3n%20de%20la%20reuni%C3%B3n.mp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D&share=cQoWvi3wN8WERZwiKS0MRJsFEgUC0NNrdLQ-XdVopFsVDRYB_g) (falta comprobar que el docente puede abrirlo) |

## 7. Repositorio y organización (1 punto)

- Una carpeta por entrega con nombre de dos dígitos y la misma estructura: `documento/`, `presentacion/`, `guion-video/`, `evidencias/` y este `README.md`. La Entrega 01 añade `herramientas/`.
- Los archivos derivados se pueden regenerar desde el repositorio con los scripts de [herramientas/](herramientas/); el orden está en [herramientas/README.md](herramientas/README.md).
- Todos los enlaces internos de los README y del informe se comprobaron (128, ninguno roto).
- Falta subir el trabajo: el informe, el guion y las diapositivas todavía no están en un commit.

## Índice de archivos

| Archivo | Descripción |
|---|---|
| [README.md](README.md) | Este documento: estado, rúbrica, índice, etiquetas y lista de verificación. |
| **documento/** | |
| [documento/INFORME_AVANCE_01.docx](documento/INFORME_AVANCE_01.docx) y [.pdf](documento/INFORME_AVANCE_01.pdf) | Informe de avance en el formato oficial CPE-UEA. Es el entregable principal; la carpeta contiene solo estos dos archivos. |
| **evidencias/** | |
| [evidencias/A1.4-inventario-activos.xlsx](evidencias/A1.4-inventario-activos.xlsx) | Inventario de 25 activos, cobertura por categoría y clasificación CID con fórmulas. |
| [evidencias/A1.5-diagrama-entorno.drawio](evidencias/A1.5-diagrama-entorno.drawio) | Diagrama del entorno con los controles propuestos, editable en diagrams.net. |
| [evidencias/A1.5-diagrama-entorno.svg](evidencias/A1.5-diagrama-entorno.svg) | Exportación vectorial del mismo diagrama. |
| [evidencias/A1.5-diagrama-entorno.png](evidencias/A1.5-diagrama-entorno.png) | Exportación en imagen, usada en el informe y en la diapositiva 4. |
| [evidencias/03_diagrama_general_entorno_inicial.md](evidencias/03_diagrama_general_entorno_inicial.md) | Diagrama Mermaid de la situación inicial. |
| [evidencias/03_diagrama_general_entorno_inicial.drawio](evidencias/03_diagrama_general_entorno_inicial.drawio) | La misma situación inicial en formato editable. |
| [evidencias/A2.4-tabla-activo-control.xlsx](evidencias/A2.4-tabla-activo-control.xlsx) | Tabla activo, amenaza, vulnerabilidad, impacto, control, NIST CSF 2.0 y origen, para 12 activos. |
| [evidencias/A3.3-matriz-riesgos.xlsx](evidencias/A3.3-matriz-riesgos.xlsx) | Matriz de 19 riesgos, mapa de calor, escalas, priorización, hoja de ruta y plan de tratamiento. |
| [evidencias/05_registro_procedencia_datos.md](evidencias/05_registro_procedencia_datos.md) | Registro de procedencia: 29 datos públicos con su fuente y 27 generados con su razón de plausibilidad. |
| **guion-video/** | |
| [guion-video/GUION_VIDEO_01.md](guion-video/GUION_VIDEO_01.md) | Guion cronometrado de 5 min 45 s, lámina por lámina. |
| **presentacion/** | |
| [presentacion/PRESENTACION_01.pptx](presentacion/PRESENTACION_01.pptx) | 11 diapositivas con el texto a decir en las notas del orador. |
| **herramientas/** | |
| [herramientas/README.md](herramientas/README.md) | Cómo regenerar las evidencias, el informe y las diapositivas. |
| [herramientas/generar_evidencias.py](herramientas/generar_evidencias.py) | Genera y verifica las tres hojas de cálculo. |
| [herramientas/armar_informe.py](herramientas/armar_informe.py) | Arma el informe a partir del documento fuente. |
| [herramientas/generar_presentacion.js](herramientas/generar_presentacion.js) | Genera las diapositivas a partir de los datos del caso y del guion. |
| [herramientas/exportar_informe_cpe_uea.py](herramientas/exportar_informe_cpe_uea.py) | Vuelca el informe en la plantilla oficial CPE-UEA (Word y PDF). |
| [herramientas/exportar_pdf.ps1](herramientas/exportar_pdf.ps1) | Con Microsoft Word, actualiza la tabla de contenido y exporta el PDF. |

## Convención de etiquetas de datos

Cada dato de los documentos, las tablas y las diapositivas lleva una de estas etiquetas, para no confundir lo oficial con lo supuesto.

| Etiqueta | Significado | Cómo se usa |
|---|---|---|
| 🟢 PÚBLICO VERIFICADO | Información obtenida de fuentes institucionales oficiales y comprobables. | Lleva su cita (por ejemplo, GPN, 2026c) y su fila P en el registro de procedencia. |
| 🟣 GENERADO | Información ficticia creada exclusivamente para el ejercicio académico. | Lleva su código G en el registro de procedencia, con la razón de plausibilidad. |
| 🟢🟣 MIXTO | Información que combina datos públicos verificados con elementos generados. | Indica las dos fuentes: la cita pública y el código G. |
| ⚪ JUICIO DEL ANALISTA | Interpretaciones, criterios técnicos, valoraciones o estimaciones realizadas por el estudiante. | Cubre, entre otros, la probabilidad, el impacto, la clasificación CID y los plazos. No es un dato oficial. |

En las diapositivas y las hojas de cálculo los símbolos se dibujan como círculos de color (verde, morado, verde con morado y blanco) para que se lean igual en cualquier equipo.

**Restricciones aplicadas:** trabajo exclusivamente documental; sin escaneos, pruebas de vulnerabilidad ni de penetración, ni acceso a plataformas institucionales; sin credenciales, datos personales de funcionarios o ciudadanos, ni información reservada.

## Qué aporta a las siguientes entregas

- El **inventario de activos** y la **matriz de riesgos** son la base del resto del trabajo. Las entregas 02, 03 y 04 añaden a esa matriz los riesgos y controles de su bloque, y la versión consolidada entra en la propuesta final (actividad 8.2).
- El **diagrama del entorno (1.5)** es el punto de partida del diagrama final de la solución (8.3).

## Lista final de verificación antes de entregar

**Contenido (criterios 1 a 3)**

- [x] Organización definida: Gobernación de Napo (caso de estudio institucional).
- [x] Subpuntos 1.1 a 3.4 desarrollados.
- [x] Las nueve evidencias de [evidencias/](evidencias/) existen y coinciden con el documento fuente (verificado al regenerarlas).
- [x] Cifras coherentes entre README, informe, documento fuente, guion y diapositivas.
- [ ] Revisar los 6 puntos de «Pendientes de verificación» del informe y decidir cuáles se resuelven antes de entregar.

**Informe y evidencias (criterio 4)**

- [x] Datos informativos completos: integrantes, carrera, docente y periodo.
- [x] Citas de no más de 5 años y bibliografía en APA 7.
- [x] Todos los enlaces internos funcionan.
- [x] Informe exportado a Word y PDF (43 páginas).
- [ ] Leer el PDF completo una vez: tablas, imágenes y saltos de página.

**Diapositivas y guion (criterio 5)**

- [x] Guion con tiempos, pantalla y texto a decir en cada lámina.
- [x] Diapositivas con lámina de fuentes y notas del orador.
- [ ] Ensayar el guion con cronómetro y ajustar si pasa de 7 minutos.

**Video (criterio 6)**

- [ ] Video grabado con la duración de 5 a 7 minutos.
- [x] Video subido y enlace puesto en este README y en el informe.
- [ ] Enlace abierto en una ventana de incógnito para comprobar que tiene permisos de acceso.
- [ ] En el video no aparecen contraseñas, correos personales ni sistemas reales.

**Etiquetas y ética**

- [x] Cada dato lleva su etiqueta (🟢, 🟣, 🟢🟣 o ⚪).
- [x] Sin contraseñas, credenciales ni claves de acceso (búsqueda automática, sin resultados).
- [x] Sin datos personales de funcionarios, ciudadanos o usuarios (solo los de los integrantes y el docente, en los datos informativos y la portada).
- [x] Sin información reservada ni diagramas internos reales: el diagrama es una réplica simulada.
- [x] Trabajo exclusivamente documental.

**Repositorio (criterio 7)**

- [x] Carpetas con nombre de dos dígitos y estructura común.
- [x] Scripts de generación versionados en `herramientas/`.
- [ ] Confirmar la visibilidad del repositorio (los nombres y correos de los integrantes aparecen en los archivos).
- [ ] Commit y push al repositorio (solo cuando se pida).
