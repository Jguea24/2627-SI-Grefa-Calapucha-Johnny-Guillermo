# Herramientas de generación

Scripts que producen los archivos derivados de la Entrega 01. Están en el repositorio para que cualquiera pueda regenerar las evidencias, el informe y las diapositivas si cambia el documento fuente. Las rutas son relativas: ejecútelos desde la carpeta indicada.

| Script | Qué genera | Requisitos | Cómo se ejecuta |
|---|---|---|---|
| [generar_evidencias.py](generar_evidencias.py) | Las hojas de cálculo `A1.4`, `A2.4` y `A3.3` en `evidencias/`, a partir de las tablas marcadas con `<!-- tabla:ID -->` en [desarrollo-secciones-1-3.md](../documento/desarrollo-secciones-1-3.md). Verifica sus fórmulas contra el documento. | Python 3.12, `openpyxl` y `pycel` | `uv run --no-project --python 3.12 --with openpyxl --with pycel python herramientas/generar_evidencias.py documento/desarrollo-secciones-1-3.md evidencias` (desde la carpeta de la entrega) |
| [armar_informe.py](armar_informe.py) | [INFORME_AVANCE_01.md](../documento/INFORME_AVANCE_01.md): une las secciones 1 a 3 del documento fuente con la portada, la introducción, los objetivos, las conclusiones, la bibliografía y los anexos. | Python 3 | `python -I herramientas/armar_informe.py .` (desde la carpeta de la entrega) |
| [generar_presentacion.js](generar_presentacion.js) | [PRESENTACION_01.pptx](../presentacion/PRESENTACION_01.pptx) (11 diapositivas). Las notas del orador salen del guion. | Node.js y `pptxgenjs` (`npm install pptxgenjs`). Opcional: `PPTX_SKILL_DIR` con el script `apply_theme.js` que fija los colores del tema. | `node herramientas/generar_presentacion.js` |
| [exportar_informe_word.py](exportar_informe_word.py) | `documento/INFORME_AVANCE_01.docx`: convierte el informe en Markdown a Word (portada, tabla de contenido, tablas con encabezado repetido, tablas anchas en hojas horizontales y bibliografía con sangría francesa). | Python 3.12 y `python-docx` | `uv run --no-project --python 3.12 --with python-docx python herramientas/exportar_informe_word.py documento/INFORME_AVANCE_01.md documento/INFORME_AVANCE_01.docx` |
| [exportar_informe_cpe_uea.py](exportar_informe_cpe_uea.py) | `documento/INFORME_CPE-UEA_01.docx`: vuelca el informe en la plantilla oficial `Formato Informe CPE-UEA.docx` (portada, apartados en sus celdas, encabezados APA 7, rótulos «Tabla N»/«Figura N», hoja de firmas y Anexo D horizontal con las tablas anchas). | Python 3.12 y `python-docx` | `uv run --no-project --python 3.12 --with python-docx python herramientas/exportar_informe_cpe_uea.py "documento/Formato Informe CPE-UEA.docx" documento/INFORME_AVANCE_01.md documento/INFORME_CPE-UEA_01.docx` y luego `exportar_pdf.ps1` |
| [exportar_pdf.ps1](exportar_pdf.ps1) | `documento/INFORME_AVANCE_01.pdf`: abre el Word, actualiza la tabla de contenido y exporta el PDF. | Windows con Microsoft Word instalado | `powershell -File herramientas\exportar_pdf.ps1 -Docx documento\INFORME_AVANCE_01.docx -Pdf documento\INFORME_AVANCE_01.pdf` |

## Orden recomendado tras un cambio

1. Editar el documento fuente [desarrollo-secciones-1-3.md](../documento/desarrollo-secciones-1-3.md).
2. Regenerar las hojas de cálculo con `generar_evidencias.py` (si falla la verificación, el script lo indica).
3. Armar el informe con `armar_informe.py`, convertirlo a Word con `exportar_informe_word.py` y exportar el PDF con `exportar_pdf.ps1`.
4. Si cambió algo que muestra el video, actualizar el guion y regenerar las diapositivas.

## Qué no hacen

- No consultan sitios ni sistemas de la Gobernación: todo el trabajo es documental.
- `armar_informe.py` contiene el texto de la introducción, los objetivos, las conclusiones y la bibliografía del informe: ese texto se edita en el propio script.
