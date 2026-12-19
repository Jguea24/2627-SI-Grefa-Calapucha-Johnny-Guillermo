# -*- coding: utf-8 -*-
"""Ensambla documento/INFORME_AVANCE_01.md: partes redactadas + Resultados tomados de desarrollo-secciones-1-3.md."""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(sys.argv[1])  # carpeta de la entrega 1
DOC = (BASE / "herramientas/desarrollo-secciones-1-3.md").read_text(encoding="utf-8")
OUT = BASE / "documento/INFORME_AVANCE_01.md"

# ---------- piezas tomadas del documento fuente ----------
def entre(a, b):
    i = DOC.index(a)
    return DOC[i:DOC.index(b, i)]

etiquetas = entre("| Etiqueta | Significado |", "\n\nCuando una frase").strip()
resultados = entre("## 1. Caracterización del entorno", "## Limitaciones del trabajo")
pendientes = entre("Estos puntos no se pueden resolver", "## Referencias").strip()
refs_doc = DOC[DOC.index("## Referencias") + len("## Referencias"):].strip().split("\n\n")

# Resultados: sin marcas de tabla, con encabezados bajados dos niveles y enlaces relativos a las evidencias
res = []
for linea in resultados.splitlines():
    if re.fullmatch(r"<!-- tabla:\S+ -->", linea.strip()):
        continue
    m = re.match(r"^(#{2,4}) (.*)$", linea)
    if m:
        nivel, texto = len(m.group(1)), m.group(2)
        if nivel == 2:
            texto = "Sección " + texto
        linea = "#" * (nivel + 1) + " " + texto
    res.append(linea)
res = "\n".join(res)
res = re.sub(r"`(evidencias/[^`]+)`", r"[\1](../\1)", res)
# La sigla se define una sola vez, en la introducción
for largo, sigla in [("Gobernación de la Provincia de Napo [GPN]", "GPN"), ("National Institute of Standards and Technology [NIST]", "NIST"),
                     ("European Union Agency for Cybersecurity [ENISA]", "ENISA"),
                     ("International Organization for Standardization [ISO] & International Electrotechnical Commission [IEC]", "ISO & IEC"),
                     ("Ministerio de Telecomunicaciones y de la Sociedad de la Información [MINTEL]", "MINTEL"),
                     ("Center for Internet Security [CIS]", "CIS"), ("Ley Orgánica de Protección de Datos Personales [LOPDP]", "LOPDP")]:
    res = res.replace(largo, sigla)
assert not re.search(r"\[(GPN|NIST|ENISA|ISO|IEC|MINTEL|CIS|LOPDP)\]", res)

UEA = ("Universidad Estatal Amazónica. (s. f.). *Guía de prácticas #01: Diseño, análisis y evaluación de un esquema integral de seguridad "
       "informática para sistemas web, bases de datos y redes LAN e inalámbricas en un entorno organizacional controlado* "
       "(Asignatura Seguridad Informática, UEA-L-UFPTI-015) [Documento institucional].")
refs = sorted([r.strip() for r in refs_doc if r.strip()] + [UEA], key=lambda r: re.sub(r"[^a-záéíóúñ0-9 ]", "", r.lower()))
bibliografia = "\n\n".join(refs)

# ---------- partes redactadas ----------
CABECERA = f"""# Informe de avance de la Guía de Prácticas #01: Entrega 01, fundamentos y riesgos

**Seguridad Informática (UEA-L-UFPTI-015) · Universidad Estatal Amazónica**
Caso de estudio: Gobernación de Napo (caso de estudio institucional)

> Estado: versión de entrega, 19 de diciembre de 2026. El informe sigue el formato UEA del Componente de Aplicación y Experimentación (introducción, desarrollo, resultados, conclusiones, bibliografía y anexos). Se entrega también en Word y PDF, generados a partir de este archivo con los scripts de herramientas/.

## Contenido

1. [Datos informativos](#datos-informativos)
2. [Introducción](#introducción)
3. [Objetivos](#objetivos)
4. [Desarrollo](#desarrollo)
5. [Resultados](#resultados)
6. [Conclusiones parciales](#conclusiones-parciales)
7. [Bibliografía](#bibliografía)
8. [Anexos](#anexos)

## Datos informativos

| Campo | Detalle |
|---|---|
| Universidad | Universidad Estatal Amazónica (UEA) |
| Carrera | Ingeniería en Tecnología de Información |
| Asignatura | Seguridad Informática (código UEA-L-UFPTI-015) |
| Unidad | Unidad N.º 4: Seguridad en Redes LAN e Inalámbricas (UEA, s. f.) |
| Práctica | N.º 1. Guía de Prácticas #01: diseño, análisis y evaluación de un esquema integral de seguridad informática para sistemas web, bases de datos y redes LAN e inalámbricas en un entorno organizacional controlado (UEA, s. f.) |
| Tipo de práctica | Prácticas experimentales de escritorio (UEA, s. f.) |
| Duración de la práctica | 32 horas (UEA, s. f.) |
| Entrega que se informa | Entrega 01: fundamentos y riesgos (actividades 1, 2 y 3 de la guía) |
| Caso de estudio | Gobernación de la Provincia de Napo, tratada como *caso de estudio institucional* |
| Integrantes | Grefa Calapucha Johnny Guillermo; Gutierres Arrobo Maria Fernanda; Toala Columba Estefany Gabriela |
| Docente | Fernandez Sanchez Edwin Gustavo |
| Periodo académico | 2026 - 2027 |
| Fecha del informe | 19 de diciembre de 2026 |
"""

INTRO = """## Introducción

### Fundamentación teórica

La seguridad de la información busca preservar tres propiedades de los activos de una organización: la confidencialidad, la integridad y la disponibilidad (CID). La norma ISO/IEC 27001:2022 exige para ello un sistema de gestión de seguridad de la información (SGSI) apoyado en un proceso de gestión de riesgos (International Organization for Standardization [ISO] & International Electrotechnical Commission [IEC], 2022c). Su norma complementaria, ISO/IEC 27002:2022, ofrece el catálogo de 93 controles, agrupados en cuatro temas: organizacionales, de personas, físicos y tecnológicos (ISO & IEC, 2022b), y ISO/IEC 27005:2022 guía la gestión de los riesgos de seguridad de la información (ISO & IEC, 2022a).

El Marco de Ciberseguridad (CSF) 2.0 del National Institute of Standards and Technology [NIST] (2024) organiza los resultados de ciberseguridad en seis funciones: gobernar, identificar, proteger, detectar, responder y recuperar. La función de gobernar es la novedad de esta versión. Por su parte, los CIS Controls v8 del Center for Internet Security [CIS] (2021) priorizan salvaguardas técnicas en tres grupos de implementación; el grupo 1 es la higiene cibernética esencial para organizaciones con recursos y experiencia limitados. Estos cuatro marcos se usan aquí de forma complementaria: ISO/IEC 27001 aporta el sistema de gestión, ISO/IEC 27002 el catálogo de controles, NIST CSF 2.0 los resultados esperados por función y CIS IG1 el punto de partida técnico.

### Antecedentes

El panorama de amenazas de la European Union Agency for Cybersecurity [ENISA] (2024) identifica, entre las amenazas principales, el ransomware, el malware, la ingeniería social y las amenazas contra los datos y contra la disponibilidad. Además, registra a la administración pública (19 %), el transporte (11 %) y las finanzas (9 %) como los sectores con más eventos entre julio de 2023 y junio de 2024. El informe de Verizon (2025) coincide en la importancia del factor humano: indica que el abuso de credenciales fue el vector de acceso inicial más frecuente (22 %) y que el elemento humano intervino en cerca del 60 % de las brechas.

En Ecuador, el Esquema Gubernamental de Seguridad de la Información (EGSI) fue expedido por el Ministerio de Telecomunicaciones y de la Sociedad de la Información [MINTEL] (2024) como el mecanismo para implementar el sistema de gestión de seguridad de la información en el sector público, y es de implementación obligatoria para las entidades públicas. Su versión vigente es la 3.0, basada en la familia NTE INEN ISO/IEC 27000, con los anexos sustituidos en octubre de 2026 (MINTEL, 2024, 2026). Por otro lado, la Ley Orgánica de Protección de Datos Personales [LOPDP] (2021) regula el tratamiento de los datos personales, incluidos los datos sensibles.

La Gobernación de la Provincia de Napo [GPN] es una entidad pública de la Función Ejecutiva (GPN, 2026b). En 2025 contó con 65 servidores públicos y otorgó 166 medidas administrativas de protección (GPN, 2026c); su distributivo de personal contempla un solo puesto de analista de tecnologías de la información (GPN, 2026a).

### Justificación

La Gobernación maneja información de alto valor, como expedientes de medidas de protección, datos de familias atendidas, información de seguridad ciudadana y recaudación (GPN, 2026c), con recursos tecnológicos limitados y presencia en todo el territorio provincial. Esa combinación vuelve pertinente un análisis de seguridad que parta del inventario de activos, los clasifique, los relacione con los estándares vigentes y priorice los riesgos según el costo y el esfuerzo de tratarlos.

La práctica es de escritorio y no puede ejecutar pruebas técnicas sobre sistemas reales. Por eso el estudio combina información pública verificada sobre la institución con una réplica simulada de su infraestructura, y distingue en cada dato su procedencia. Esta Entrega 01 sienta la base que las entregas 2 (seguridad web), 3 (bases de datos) y 4 (redes LAN e inalámbricas y propuesta final) ampliarán sobre una matriz de riesgos única.

## Objetivos

### Objetivo general

Caracterizar el entorno tecnológico de la Gobernación de Napo (caso de estudio institucional) y analizarlo con los fundamentos, modelos y estándares de la seguridad informática, para identificar sus activos, amenazas y riesgos y proponer medidas de seguridad física y lógica priorizadas.

### Objetivos específicos

1. Describir el contexto de la organización, inventariar sus activos de información, clasificarlos según confidencialidad, integridad y disponibilidad y representar su entorno en un diagrama (sección 1 de la guía).
2. Aplicar los conceptos básicos de seguridad al caso, relacionarlo con ISO/IEC 27001 e ISO/IEC 27002, NIST CSF 2.0 y CIS Controls v8 IG1, y definir medidas de seguridad física y lógica adecuadas a su presupuesto (sección 2).
3. Identificar las amenazas internas y externas y los perfiles de atacantes, y construir una matriz de riesgos de 5×5 con su mapa de calor (sección 3).
4. Priorizar los riesgos con criterios justificados y elaborar una hoja de ruta de tratamiento, respetando las restricciones éticas de la práctica y el etiquetado de la procedencia de los datos.
"""

DESARROLLO = f"""## Desarrollo

### Escenario

La práctica se desarrolló en dos planos, de acuerdo con la orientación de la guía de combinar una fuente primaria de información con escenarios de escritorio (UEA, s. f.):

- **Plano documental 🟢.** Revisión de la información pública de la Gobernación de Napo, cuya sede está en Tena, provincia de Napo: portal institucional, organigrama, documentos de transparencia (LOTAIP) e informe de rendición de cuentas 2025, consultados el 18 de diciembre de 2026.
- **Plano técnico 🟣.** Réplica simulada de la infraestructura (red, servidores, bases de datos y controles), construida para el ejercicio porque la infraestructura real no es pública. Las vulnerabilidades analizadas son supuestas para esa réplica y no constituyen hallazgos sobre los sistemas de la institución.

El trabajo se realizó íntegramente en escritorio. No se realizaron escaneos, pruebas de vulnerabilidad, pruebas de penetración, auditorías técnicas ni accesos a plataformas institucionales, ni se ejecutaron comandos o herramientas de diagnóstico sobre la infraestructura de la Gobernación.

### Procedimiento

1. **Revisión documental.** Lectura de las fuentes públicas de la institución. De los documentos oficiales, que contienen nombres y contactos de servidores públicos, solo se tomaron cifras y cargos.
2. **Caracterización y réplica.** Descripción del contexto de la organización y diseño de la réplica simulada, con su diagrama general.
3. **Inventario y clasificación.** Identificación de 25 activos (ACT-01 a ACT-25) en las nueve categorías de la guía y valoración de cada uno con una escala de 1 a 3 para confidencialidad, integridad y disponibilidad.
4. **Relación con estándares y medidas.** Aplicación de los conceptos básicos al caso, relación con ISO/IEC 27001, ISO/IEC 27002, NIST CSF 2.0 y CIS Controls v8 IG1, definición de diez medidas y construcción de la tabla activo-amenaza-vulnerabilidad-impacto-control. Los identificadores de control se verificaron contra fuentes públicas (anexo B).
5. **Riesgos.** Identificación de amenazas y perfiles de atacantes, matriz de riesgos de 5×5 con mapa de calor, priorización con tres criterios y hoja de ruta por horizontes de tiempo.
6. **Trazabilidad.** Registro de la procedencia de cada dato y verificación de la coherencia entre el documento y las hojas de cálculo de evidencia.

### Etiquetado de datos

Cada dato del informe lleva una etiqueta que indica su procedencia, para no confundir una estimación con un dato oficial:

{etiquetas}

Cuando una frase combina tipos de información, cada parte lleva su etiqueta. Las estimaciones se identifican con la palabra *estimación*. El [registro de procedencia de datos](../evidencias/05_registro_procedencia_datos.md) lista 29 datos públicos (P01 a P29), cada uno con su fuente, y 27 datos generados (G01 a G27), cada uno con su razón de plausibilidad y las reglas de generación aplicadas.

### Restricciones éticas aplicadas

- No se incluyen contraseñas, credenciales ni claves de acceso.
- No se incluyen datos personales de funcionarios, ciudadanos ni usuarios.
- No se revela información institucional reservada ni se usan diagramas internos reales no públicos.
- Solo se usa información pública para describir la institución, y la información ficticia necesaria para completar el ejercicio se identifica con su etiqueta.
- Ninguna información generada se presenta como oficial.

### Herramientas

Las tablas del documento fuente se transformaron en hojas de cálculo (.xlsx) con fórmulas para el nivel de criticidad, el nivel de riesgo, el mapa de calor y el riesgo residual. Los diagramas se elaboraron en draw.io (editable, con exportaciones SVG y PNG) y en Mermaid. Los identificadores de control se contrastaron con los textos oficiales de NIST CSF 2.0 y de la tabla de grupos de implementación de CIS Controls v8, y con un listado público de los controles de ISO/IEC 27002:2022.
"""

RESUMEN = """## Resultados

Los resultados siguen las tres secciones de la guía. La tabla resume las cifras principales; el detalle y las tablas completas figuran en las secciones 1, 2 y 3 que siguen. Las hojas de cálculo con las tablas están en los [anexos](#anexos).

| Resultado | Cifra |
|---|---|
| Activos de información inventariados | 25 en 9 categorías (6 públicos 🟢, 9 mixtos 🟢🟣 y 10 generados 🟣) |
| Clasificación CID | 4 activos de nivel Crítico, 15 Alto, 5 Medio y 1 Bajo |
| Conceptos aplicados con ejemplo concreto | 8 de 8 |
| Identificadores de estándares usados | 39 controles de ISO/IEC 27002:2022, 29 subcategorías de NIST CSF 2.0 y 41 salvaguardas de CIS v8 IG1, más 6 salvaguardas fuera del IG1 señaladas aparte |
| Medidas de seguridad física y lógica | 10, de las cuales 8 tienen costo bajo |
| Amenazas y perfiles de atacantes | 12 amenazas y 7 perfiles |
| Riesgos en la matriz de 5×5 | 19: 3 críticos, 11 altos, 4 moderados y 1 bajo |
| Riesgo residual estimado tras el plan ⚪ | 0 críticos, 3 altos, 11 moderados y 5 bajos |

"""

CONCLUSIONES = f"""## Conclusiones parciales

1. **Entorno y activos.** Se caracterizó la Gobernación de Napo y se inventariaron 25 activos que cubren las nueve categorías de la guía. De ellos, 4 son de criticidad CID máxima (el servidor de directorio y archivos, la base de datos de atenciones y medidas de protección, el directorio de cuentas y los expedientes de medidas de protección), y 15 más son de nivel Alto. Los datos se distribuyen en 6 públicos, 9 mixtos y 10 generados, de modo que cada afirmación puede rastrearse hasta su procedencia.
2. **Fundamentos y estándares.** Los ocho conceptos básicos se aplicaron con ejemplos concretos y el caso se relacionó con las cláusulas de ISO/IEC 27001:2022, los controles de ISO/IEC 27002:2022, las subcategorías de NIST CSF 2.0 y las salvaguardas de CIS Controls v8. Se definieron diez medidas de seguridad física y lógica, ocho de ellas de costo bajo, adecuadas al presupuesto público de la institución y a su único puesto de TI.
3. **Riesgos.** La matriz de 5×5 contiene 19 riesgos: 3 críticos (robo de credenciales por phishing, ransomware y suplantación de autoridades por correo), 11 altos, 4 moderados y 1 bajo. Los riesgos de mayor nivel se concentran en los activos de mayor criticidad CID y tienen controles de costo bajo, como la autenticación multifactor, la autenticación del dominio de correo y los permisos por rol.
4. **Priorización.** Con el nivel, el impacto en la operación y el costo y esfuerzo como criterios, tres riesgos de nivel alto (R03, R04 y R05) se tratan en 1 a 3 meses por su impacto catastrófico sobre las personas protegidas. La hoja de ruta ubica 4 riesgos en 0 a 30 días, 8 en 1 a 3 meses y 7 en 3 a 6 meses, y acepta uno con revisión anual; R02 figura en los dos primeros horizontes porque se trata en dos fases.
5. **Riesgo residual.** Con el plan aplicado no quedaría ningún riesgo crítico. Los tres altos que persisten conservan impacto catastrófico, por lo que deben mantenerse bajo monitoreo y aceptarse formalmente por la máxima autoridad.
6. **Alcance y límites.** Toda la infraestructura técnica, las vulnerabilidades y las estimaciones de probabilidad e impacto son supuestas o son juicio del analista; no constituyen hallazgos sobre los sistemas reales de la Gobernación. La matriz de riesgos queda lista para ampliarse con las entregas 2, 3 y 4.

### Limitaciones del trabajo

{pendientes}
"""

ANEXOS = """## Anexos

### Anexo A. Evidencias del trabajo

| Anexo | Descripción | Archivo | Sección |
|---|---|---|---|
| A.1 | Documento fuente con las secciones 1, 2 y 3 desarrolladas | [desarrollo-secciones-1-3.md](../herramientas/desarrollo-secciones-1-3.md) | Todas |
| A.2 | Inventario de activos y clasificación CID, con cobertura de categorías y origen del dato | [A1.4-inventario-activos.xlsx](../evidencias/A1.4-inventario-activos.xlsx) | 1.3 y 1.4 |
| A.3 | Diagrama del entorno con los controles propuestos (editable) | [A1.5-diagrama-entorno.drawio](../evidencias/A1.5-diagrama-entorno.drawio) | 1.5 |
| A.4 | Diagrama del entorno con los controles propuestos (vectorial y PNG) | [A1.5-diagrama-entorno.svg](../evidencias/A1.5-diagrama-entorno.svg), [A1.5-diagrama-entorno.png](../evidencias/A1.5-diagrama-entorno.png) | 1.5 |
| A.5 | Diagrama de la situación inicial, con los controles existentes y los ausentes (Mermaid) | [03_diagrama_general_entorno_inicial.md](../evidencias/03_diagrama_general_entorno_inicial.md) | 1.5 |
| A.6 | Diagrama de la situación inicial (editable) | [03_diagrama_general_entorno_inicial.drawio](../evidencias/03_diagrama_general_entorno_inicial.drawio) | 1.5 |
| A.7 | Registro de procedencia de datos: datos públicos con su fuente, datos generados con su razón de plausibilidad y reglas de generación | [05_registro_procedencia_datos.md](../evidencias/05_registro_procedencia_datos.md) | 1 a 3 |
| A.8 | Tabla relacional activo, amenaza, vulnerabilidad, impacto, control y NIST CSF 2.0 | [A2.4-tabla-activo-control.xlsx](../evidencias/A2.4-tabla-activo-control.xlsx) | 2.4 |
| A.9 | Matriz de riesgos, mapa de calor, escalas, priorización, hoja de ruta y plan de tratamiento | [A3.3-matriz-riesgos.xlsx](../evidencias/A3.3-matriz-riesgos.xlsx) | 3.3 y 3.4 |
| A.10 | Guion cronometrado del video (5 min 45 s) | [GUION_VIDEO_01.md](../guion-video/GUION_VIDEO_01.md) | Todas |
| A.11 | Diapositivas del video (11, con notas del orador) | [PRESENTACION_01.pptx](../presentacion/PRESENTACION_01.pptx) | Todas |
| A.12 | Enlace del video, con permisos de acceso habilitados | [Ver el video de la entrega](https://ueaeduec.sharepoint.com/:v:/r/sites/ReunionesPersonales_ki7lyr/_layouts/15/stream.aspx?id=%2Fsites%2FReunionesPersonales_ki7lyr%2FDocumentos%20compartidos%2FClases%20reservado%2FRecordings%2FSI_PRACTICA_1_AVANCE-20261219_161404-Grabaci%C3%B3n%20de%20la%20reuni%C3%B3n.mp4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D&share=cQoWvi3wN8WERZwiKS0MRJsFEgUC0NNrdLQ-XdVopFsVDRYB_g) | Todas |
| A.13 | Scripts que regeneran las evidencias, el informe y las diapositivas | [herramientas/](../herramientas/README.md) | Todas |

### Anexo B. Verificación de los identificadores de control

| Estándar | Identificadores usados | Cómo se verificaron | Observación |
|---|---|---|---|
| NIST CSF 2.0 | 29 subcategorías | Contraste uno a uno con el texto del apéndice A de NIST CSWP 29 (NIST, 2024) | Todas existen. |
| CIS Controls v8 | 41 salvaguardas del IG1 y 6 de IG2 e IG3 | Contraste con la tabla oficial de grupos de implementación (153 salvaguardas; 56 en el IG1) | Las 41 pertenecen al IG1. Las 6 restantes (8.4, 8.9, 9.5, 12.2 y 16.1 del IG2; 13.10 del IG3) se señalan aparte. |
| ISO/IEC 27002:2022 | 39 controles | Contraste con un listado público de los 93 controles; la norma es de pago | Todos existen. El listado no es la norma oficial, por lo que se recomienda un contraste final con el texto licenciado. |
| ISO/IEC 27001:2022 | Cláusulas 4 a 10 y subcláusulas citadas | Listado público de las cláusulas; las subcláusulas 6.1.2, 6.1.3 y 6.3 se confirmaron solo en fuentes secundarias | Pendiente de contraste con el texto de la norma. |
| EGSI | Acuerdos MINTEL-MINTEL-2024-0003 y 2026-0008 | Lectura del texto publicado en el Registro Oficial (2024) y del texto consolidado con la reforma (2026) | Versión 3.0, basada en NTE INEN ISO/IEC 27001, 27002 y 27005. |

### Anexo C. Glosario de siglas

| Sigla | Significado |
|---|---|
| CID | Confidencialidad, integridad y disponibilidad |
| CIS | Center for Internet Security |
| EDR | Detección y respuesta en los puntos finales (*endpoint detection and response*) |
| EGSI | Esquema Gubernamental de Seguridad de la Información |
| IG1 | Grupo de implementación 1 de CIS Controls v8 |
| LOPDP | Ley Orgánica de Protección de Datos Personales |
| MFA | Autenticación multifactor |
| SGSI | Sistema de gestión de seguridad de la información |
| SIEM | Gestión de eventos e información de seguridad |
| VLAN | Red de área local virtual |
"""

PARTES = [CABECERA, INTRO, DESARROLLO, RESUMEN, res.strip() + "\n", CONCLUSIONES,
          "## Bibliografía\n\nTodas las referencias fechadas son de 2021 a 2026. Las referencias sin fecha (s. f.) son páginas institucionales o documentos sin año de publicación visible.\n\n" + bibliografia + "\n",
          ANEXOS]
OUT.write_text("\n".join(PARTES), encoding="utf-8")
print("escrito", OUT, len(OUT.read_text(encoding="utf-8").splitlines()), "líneas")
