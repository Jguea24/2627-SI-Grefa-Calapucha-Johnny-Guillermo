# Informe de avance de la Guía de Prácticas #01: Entrega 01, fundamentos y riesgos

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

## Introducción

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

## Desarrollo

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

| Etiqueta | Significado |
|---|---|
| 🟢 **PÚBLICO VERIFICADO** | Dato tomado de fuentes institucionales oficiales y comprobables. |
| 🟣 **GENERADO** | Información ficticia creada exclusivamente para el ejercicio académico. |
| 🟢🟣 **MIXTO** | Combina datos públicos verificados con elementos generados. |
| ⚪ **JUICIO DEL ANALISTA** | Interpretaciones, valoraciones, criterios técnicos o estimaciones del estudiante. |

Cuando una frase combina tipos de información, cada parte lleva su etiqueta. Las estimaciones se identifican con la palabra *estimación*. El [registro de procedencia de datos](../evidencias/05_registro_procedencia_datos.md) lista 29 datos públicos (P01 a P29), cada uno con su fuente, y 27 datos generados (G01 a G27), cada uno con su razón de plausibilidad y las reglas de generación aplicadas.

### Restricciones éticas aplicadas

- No se incluyen contraseñas, credenciales ni claves de acceso.
- No se incluyen datos personales de funcionarios, ciudadanos ni usuarios.
- No se revela información institucional reservada ni se usan diagramas internos reales no públicos.
- Solo se usa información pública para describir la institución, y la información ficticia necesaria para completar el ejercicio se identifica con su etiqueta.
- Ninguna información generada se presenta como oficial.

### Herramientas

Las tablas del documento fuente se transformaron en hojas de cálculo (.xlsx) con fórmulas para el nivel de criticidad, el nivel de riesgo, el mapa de calor y el riesgo residual. Los diagramas se elaboraron en draw.io (editable, con exportaciones SVG y PNG) y en Mermaid. Los identificadores de control se contrastaron con los textos oficiales de NIST CSF 2.0 y de la tabla de grupos de implementación de CIS Controls v8, y con un listado público de los controles de ISO/IEC 27002:2022.

## Resultados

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


### Sección 1. Caracterización del entorno organizacional y activos de información

#### 1.1 Selección del entorno organizacional

Se selecciona como caso de estudio una entidad pública real: la Gobernación de la Provincia de Napo 🟢 (GPN, 2026c). La guía pide un nombre ficticio; al tratarse de un estudio documental de una institución pública, se usa su nombre con la etiqueta *caso de estudio institucional* y todos los componentes técnicos son ficticios 🟣.

Criterios de selección ⚪:

- Corresponde a uno de los tipos de organización que propone la guía (entidad pública) y publica información verificable sobre su estructura, personal, presupuesto y resultados.
- Maneja información de alto valor: expedientes de medidas administrativas de protección, datos de familias atendidas por el Registro Social, información de seguridad ciudadana y recaudación fiscal 🟢 (GPN, 2026c).
- Opera con recursos tecnológicos limitados, con un solo puesto de analista de TI 🟢 (GPN, 2026a), y con presencia en todo el territorio provincial 🟢 (GPN, 2026b). Estas condiciones hacen relevante el análisis de seguridad.

#### 1.2 Contexto general de la organización

| Aspecto | Descripción |
|---|---|
| **Nombre** | Gobernación de Napo (caso de estudio institucional). Nombre oficial: Gobernación de la Provincia de Napo 🟢 (GPN, 2026c). |
| **Actividad principal** | Entidad pública de la Función Ejecutiva 🟢 (GPN, 2026b) cuya misión es "direccionar y orientar la política del Gobierno Nacional en la provincia", junto con los planes del Ministerio de Gobierno, "para el fortalecimiento de la gobernabilidad y la seguridad interna" 🟢 (GPN, s. f.-d). Preside el Gabinete Provincial, el Comité Provincial de Seguridad Ciudadana y el Comité de Operaciones de Emergencias provincial 🟢 (GPN, s. f.-b). |
| **Número aproximado de usuarios** | *Internos:* 65 servidores públicos en 2025 🟢 (GPN, 2026c); se estiman unas 65 cuentas de usuario en los sistemas institucionales (ACT-12) ⚪ (estimación). *Externos:* la ciudadanía de los 5 cantones y 20 parroquias rurales de la provincia 🟢 (GPN, 2026b). En 2025 la institución atendió 496 demandas ciudadanas, a 7.517 familias a través del Registro Social y a más de 10.530 personas en 38 brigadas sociales; emitió 1.109 permisos anuales de funcionamiento, autorizó 262 eventos públicos, supervisó 16.431 locales y otorgó 166 medidas administrativas de protección 🟢 (GPN, 2026c). |
| **Áreas o departamentos** | Según el organigrama publicado 🟢 (GPN, s. f.-c): Despacho de la Gobernación; procesos adjetivos: Asesoría Jurídica, Administración del Talento Humano, Planificación y Gestión Estratégica, Administrativa Financiera, Comunicación Social y Tecnologías de la Información; procesos sustantivos: Jefaturas Políticas, Tenencias Políticas, Intendencia General de Policía, Subintendencia General de Policía y Comisarías Nacionales de Policía. El distributivo de personal contempla puestos para 5 jefaturas políticas, 20 tenencias políticas y 5 comisarías nacionales 🟢 (GPN, 2026a). Las unidades coinciden con la estructura de las gobernaciones del artículo 11 del Acuerdo Ministerial Nro. 155 🟢 (Ministerio de Gobierno [MDG], 2024). |
| **Servicios tecnológicos utilizados** | Portal web institucional (ACT-09) con transparencia, rendición de cuentas y noticias 🟢 (GPN, s. f.-a). Correo electrónico con dominio institucional (ACT-25) 🟢 (GPN, 2026d), cuya plataforma no es pública y se asume en la nube 🟣. Enlaces a servicios electrónicos del Estado (ACT-11), como gestión documental (Quipux), firma electrónica y compras públicas 🟢 (GPN, s. f.-a). Ofimática, directorio de usuarios (ACT-12), carpetas compartidas (ACT-04) y mensajería 🟣. |
| **Sistemas de información principales** | SITMINT (ACT-10), sistema del Ministerio de Gobierno con el que se recaudaron USD 49.390,34 en 2025 por permisos, rifas, arriendos y sellos de clausura 🟢 (GPN, 2026c). Plataformas del Estado (ACT-11): gestión documental gubernamental, enlazada desde el portal 🟢, que se asume en uso para oficios y memorandos ⚪; Registro Social, a través del cual se atendió a 7.517 familias 🟢 (GPN, 2026c), con uso supuesto de su plataforma informática ⚪; y contratación pública, con 91 procesos por USD 48.082,51 en 2025 🟢 (GPN, 2026c). Sistema local de registro de atenciones ciudadanas y medidas de protección (ACT-05 y ACT-07) 🟣. |
| **Conectividad interna y externa** | 🟣 Réplica: red LAN cableada (ACT-20) en la sede de Tena (ubicación 🟢, GPN, s. f.-a), Wi-Fi institucional y de invitados (ACT-21) y enlace de internet de fibra con un proveedor local, protegido por un firewall perimetral (ACT-22). Las oficinas territoriales usan internet comercial o móvil (ACT-23) y acceden a las plataformas del Estado por HTTPS, sin VPN hacia la sede. |
| **Necesidades de protección** | ⚪ (1) Confidencialidad de los expedientes de medidas de protección (ACT-14) y de los datos personales de la ciudadanía (ACT-17), regulados por la LOPDP (2021). (2) Confidencialidad e integridad de la información de seguridad ciudadana (ACT-15), más aún con la Central de Inteligencia que la institución proyecta crear 🟢 (GPN, 2026c). (3) Integridad de permisos (ACT-08), resoluciones (ACT-19), recaudación (ACT-10 y ACT-16) y documentos firmados (ACT-13). (4) Disponibilidad para coordinar emergencias y para la atención en territorio (ACT-23 y ACT-25). (5) Cumplimiento del Esquema Gubernamental de Seguridad de la Información (MINTEL, 2024). (6) Reducir la dependencia de un único puesto de TI 🟢 (GPN, 2026a), en un contexto de limitaciones de recursos humanos, logísticos y financieros que la propia institución reconoce 🟢 (GPN, 2026c). |

#### 1.3 Principales activos de información

El inventario identifica 25 activos y cubre las nueve categorías de la guía, como muestra la tabla de cobertura que sigue al inventario. Cada activo tiene un identificador de ACT-01 a ACT-25, que se mantiene en el resto del documento, en el diagrama y en las hojas de cálculo.

La columna *Origen del dato* indica de dónde proviene la descripción de cada activo: 🟢 de fuentes oficiales, 🟣 generada para la réplica o 🟢🟣 combinada. La columna *Fuente* da la cita de los datos públicos y el identificador de cada dato generado en el registro de procedencia ([evidencias/05_registro_procedencia_datos.md](../evidencias/05_registro_procedencia_datos.md)). La unidad responsable es una asignación del analista ⚪ basada en el organigrama 🟢.

| ID | Categoría | Activo | Descripción en el caso | Unidad responsable | Origen del dato | Fuente |
|---|---|---|---|---|---|---|
| ACT-01 | Equipos informáticos | Estaciones de trabajo de la sede | Computadores de escritorio y portátiles del personal de la sede en Tena. | Tecnologías de la Información | 🟣 | Registro G01 |
| ACT-02 | Equipos informáticos | Equipos de las oficinas territoriales | Computadores y portátiles de jefaturas políticas, tenencias políticas y comisarías 🟢 (oficinas); equipamiento supuesto 🟣. | Jefaturas Políticas y TI | 🟢🟣 | GPN, 2026a; registro G02 |
| ACT-03 | Equipos informáticos | Impresoras y escáneres multifunción | Impresión y digitalización de oficios y expedientes. | Administrativa Financiera | 🟣 | Registro G03 |
| ACT-04 | Servidores | Servidor de directorio y archivos | Controlador de dominio y carpetas compartidas por unidad. | Tecnologías de la Información | 🟣 | Registro G04 |
| ACT-05 | Servidores | Servidor de aplicaciones | Aloja el sistema local de atenciones ciudadanas y medidas de protección. | Tecnologías de la Información | 🟣 | Registro G05 |
| ACT-06 | Servidores | NAS de respaldo | Copias de seguridad diarias del servidor de archivos y de la base de datos, en la misma red. | Tecnologías de la Información | 🟣 | Registro G06 |
| ACT-07 | Bases de datos | BD de atenciones ciudadanas y medidas de protección | Registra demandas ciudadanas (496 en 2025) y medidas administrativas de protección (166) 🟢; motor y estructura supuestos 🟣. | Despacho y Tenencias Políticas | 🟢🟣 | GPN, 2026c; registro G07 |
| ACT-08 | Bases de datos | Registros de permisos y eventos | Permisos anuales de funcionamiento (1.109) y eventos públicos autorizados (262) 🟢; soporte en SITMINT y hojas de cálculo supuesto 🟣. | Intendencia General de Policía | 🟢🟣 | GPN, 2026c; registro G08 |
| ACT-09 | Aplicaciones web | Portal web institucional | Publica transparencia (LOTAIP), rendición de cuentas y noticias 🟢; alojamiento externo supuesto 🟣. | Comunicación Social y TI | 🟢🟣 | GPN, s. f.-a; registro G09 |
| ACT-10 | Aplicaciones web | SITMINT (Ministerio de Gobierno) | Sistema de recaudación por permisos, rifas, arriendos y sellos de clausura (USD 49.390,34 en 2025). | Administrativa Financiera | 🟢 | GPN, 2026c |
| ACT-11 | Aplicaciones web | Plataformas del Estado | Gestión documental (Quipux), Registro Social, contratación pública y firma electrónica, enlazadas desde el portal o reportadas en la rendición de cuentas. | Varias unidades | 🟢 | GPN, s. f.-a; GPN, 2026c |
| ACT-12 | Sistemas de autenticación | Directorio de cuentas y credenciales | Cuentas de usuario del dominio y del correo (unas 65, estimación ⚪) y cuentas administrativas. | Tecnologías de la Información | 🟣 | Registro G10 |
| ACT-13 | Sistemas de autenticación | Certificados de firma electrónica | Certificados y dispositivos de firma de las autoridades y servidores que firman documentos oficiales 🟢 (servicio enlazado en el portal); custodia supuesta 🟣. | Despacho | 🟢🟣 | GPN, s. f.-a; registro G11 |
| ACT-14 | Información sensible | Expedientes de medidas administrativas de protección | Datos de las personas protegidas y de los hechos que motivan cada medida (166 medidas en 2025). | Tenencias Políticas y Comisarías | 🟢 | GPN, 2026c |
| ACT-15 | Información sensible | Información de seguridad ciudadana | Planificación y resultados de operativos (6.160 en 2025) y actas del Consejo de Seguridad Provincial. | Intendencia General de Policía y Despacho | 🟢 | GPN, 2026c |
| ACT-16 | Información sensible | Información financiera y de recaudación | Presupuesto (USD 1.089.142,17 asignados en 2025), pagos y recaudación. | Administrativa Financiera | 🟢 | GPN, 2026c; GPN, 2026d |
| ACT-17 | Información sensible | Datos personales de ciudadanos | Datos de familias atendidas por el Registro Social (7.517), de solicitantes de permisos y de demandas ciudadanas. | Varias unidades | 🟢 | GPN, 2026c |
| ACT-18 | Información sensible | Expedientes del personal | Datos laborales y personales de los 65 servidores públicos 🟢; sistema de archivo supuesto 🟣. | Administración del Talento Humano | 🟢🟣 | GPN, 2026c; registro G12 |
| ACT-19 | Información sensible | Documentación oficial | Oficios, memorandos, resoluciones y actas 🟢, en papel y en gestión documental 🟣. | Despacho y todas las unidades | 🟢🟣 | GPN, s. f.-a; registro G13 |
| ACT-20 | Redes LAN e inalámbricas | Red LAN de la sede | Switch núcleo, switches de acceso y cableado estructurado. | Tecnologías de la Información | 🟣 | Registro G14 |
| ACT-21 | Redes LAN e inalámbricas | Red inalámbrica | Puntos de acceso Wi-Fi institucional y de invitados. | Tecnologías de la Información | 🟣 | Registro G15 |
| ACT-22 | Redes LAN e inalámbricas | Firewall perimetral y enlace a internet | Firewall con funciones UTM y enlace de fibra con un proveedor local. | Tecnologías de la Información | 🟣 | Registro G16 |
| ACT-23 | Redes LAN e inalámbricas | Conectividad de oficinas territoriales | Internet comercial o móvil en jefaturas, tenencias y comisarías 🟢 (oficinas); enlaces supuestos 🟣. | Tecnologías de la Información y Jefaturas Políticas | 🟢🟣 | GPN, 2026a; registro G17 |
| ACT-24 | Dispositivos móviles | Teléfonos móviles | Teléfonos institucionales y personales usados para coordinar operativos y emergencias. | Todas las unidades | 🟣 | Registro G18 |
| ACT-25 | Servicios en la nube | Correo y almacenamiento en la nube | Correo con dominio institucional 🟢; plataforma en la nube supuesta 🟣. | Tecnologías de la Información | 🟢🟣 | GPN, 2026d; registro G19 |

Cobertura de las categorías de la guía:

| Categoría de la guía | Activos | Cantidad |
|---|---|---|
| Equipos informáticos | ACT-01 a ACT-03 | 3 |
| Servidores | ACT-04 a ACT-06 | 3 |
| Bases de datos | ACT-07 y ACT-08 | 2 |
| Aplicaciones web | ACT-09 a ACT-11 | 3 |
| Sistemas de autenticación | ACT-12 y ACT-13 | 2 |
| Información sensible | ACT-14 a ACT-19 | 6 |
| Redes LAN e inalámbricas | ACT-20 a ACT-23 | 4 |
| Dispositivos móviles | ACT-24 | 1 |
| Servicios en la nube | ACT-25 | 1 |
| Total | 9 categorías | 25 |

Por origen del dato hay 6 activos 🟢, 9 🟢🟣 y 10 🟣. Los activos generados corresponden sobre todo a la infraestructura técnica (servidores, red y directorio de cuentas), que no es pública.

Evidencias: [evidencias/A1.4-inventario-activos.xlsx](../evidencias/A1.4-inventario-activos.xlsx) (hojas *Inventario*, con la cobertura por categoría y por origen, y *Clasificación CID*) y [evidencias/05_registro_procedencia_datos.md](../evidencias/05_registro_procedencia_datos.md).

#### 1.4 Clasificación de los activos según confidencialidad, integridad y disponibilidad

Cada activo se valora de 1 a 3 en confidencialidad (C), integridad (I) y disponibilidad (D) con la siguiente escala ⚪:

| Nivel | Confidencialidad | Integridad | Disponibilidad |
|---|---|---|---|
| 1 Bajo | Información pública o de difusión institucional. | Un error tiene efectos menores y se corrige sin consecuencias. | Puede estar indisponible más de una semana. |
| 2 Medio | Información de uso interno. | Un error afecta trámites o procesos internos. | Tolera de uno a tres días sin servicio. |
| 3 Alto | Información reservada, de seguridad o datos personales sensibles. | Una alteración tiene efectos legales, financieros o sobre los derechos de las personas. | Menos de 24 horas sin servicio afectan la atención, la seguridad o las emergencias. |

La criticidad es la suma C + I + D y se expresa en cuatro niveles: de 3 a 4, Bajo; de 5 a 6, Medio; de 7 a 8, Alto; y 9, Crítico. La justificación de cada activo resume en una frase el criterio del analista ⚪.

| ID | Activo | C | I | D | Total | Criticidad | Justificación ⚪ |
|---|---|---|---|---|---|---|---|
| ACT-01 | Estaciones de trabajo de la sede | 2 | 2 | 2 | 6 | Medio | Guardan información de uso interno y la falla de un equipo afecta a un solo puesto, que tolera de uno a tres días de reposición. |
| ACT-02 | Equipos de las oficinas territoriales | 2 | 2 | 2 | 6 | Medio | Procesan trámites internos y la falla de un equipo afecta a una sola oficina territorial, no a toda la institución. |
| ACT-03 | Impresoras y escáneres multifunción | 2 | 1 | 1 | 4 | Bajo | Solo exponen documentos internos durante la impresión, y su falla se suple con otros equipos sin afectar los servicios. |
| ACT-04 | Servidor de directorio y archivos | 3 | 3 | 3 | 9 | Crítico | Concentra las cuentas y las carpetas de todas las unidades, incluidos los expedientes de protección, y su caída detiene la sede. |
| ACT-05 | Servidor de aplicaciones | 3 | 3 | 2 | 8 | Alto | Procesa datos de personas protegidas y de ciudadanos, pero la atención puede seguir con registros manuales de uno a tres días. |
| ACT-06 | NAS de respaldo | 3 | 3 | 2 | 8 | Alto | Guarda copias de toda la información sensible, aunque su indisponibilidad no detiene la operación diaria. |
| ACT-07 | BD de atenciones ciudadanas y medidas de protección | 3 | 3 | 3 | 9 | Crítico | Reúne datos de personas protegidas cuya divulgación o alteración las pone en riesgo, y las medidas urgentes exigen consultarla el mismo día. |
| ACT-08 | Registros de permisos y eventos | 2 | 3 | 2 | 7 | Alto | Respalda permisos y autorizaciones con efectos legales, aunque su contenido es de uso interno y tolera demoras de uno a tres días. |
| ACT-09 | Portal web institucional | 1 | 3 | 2 | 6 | Medio | Difunde información pública, pero una alteración publicaría información oficial falsa; su caída es tolerable de uno a tres días. |
| ACT-10 | SITMINT (Ministerio de Gobierno) | 2 | 3 | 2 | 7 | Alto | Registra la recaudación, cuya alteración tiene efectos financieros, con datos de uso interno que no exigen disponibilidad inmediata. |
| ACT-11 | Plataformas del Estado | 3 | 3 | 2 | 8 | Alto | Dan acceso a datos del Registro Social, a documentos oficiales y a contrataciones, que tienen efectos legales si se alteran. |
| ACT-12 | Directorio de cuentas y credenciales | 3 | 3 | 3 | 9 | Crítico | Sus credenciales abren el acceso a todos los demás activos y, si el directorio falla, nadie puede iniciar sesión. |
| ACT-13 | Certificados de firma electrónica | 3 | 3 | 2 | 8 | Alto | Su uso indebido permite firmar documentos oficiales en nombre de otra persona, con efectos legales. |
| ACT-14 | Expedientes de medidas administrativas de protección | 3 | 3 | 3 | 9 | Crítico | Su divulgación puede poner en riesgo a las personas protegidas, y las medidas urgentes exigen consultarlos el mismo día. |
| ACT-15 | Información de seguridad ciudadana | 3 | 3 | 2 | 8 | Alto | Su filtración compromete operativos y la seguridad de las personas, aunque su consulta tolera demoras de uno a tres días. |
| ACT-16 | Información financiera y de recaudación | 2 | 3 | 2 | 7 | Alto | Una alteración tiene efectos financieros y legales; es información de uso interno, y parte de ella se publica por transparencia. |
| ACT-17 | Datos personales de ciudadanos | 3 | 2 | 2 | 7 | Alto | Son datos personales protegidos por la LOPDP, cuya divulgación vulnera los derechos de sus titulares. |
| ACT-18 | Expedientes del personal | 3 | 2 | 1 | 6 | Medio | Contienen datos personales del personal, pero se consultan con poca frecuencia y un error solo afecta trámites internos. |
| ACT-19 | Documentación oficial | 2 | 3 | 2 | 7 | Alto | Oficios, resoluciones y actas tienen efectos legales si se alteran, aunque la mayoría son de uso interno. |
| ACT-20 | Red LAN de la sede | 2 | 2 | 3 | 7 | Alto | Toda la sede depende de ella para acceder a servidores, correo e internet. |
| ACT-21 | Red inalámbrica | 2 | 2 | 2 | 6 | Medio | Transporta tráfico interno, pero, si falla, el personal puede seguir trabajando en la red cableada. |
| ACT-22 | Firewall perimetral y enlace a internet | 2 | 3 | 3 | 8 | Alto | Una configuración alterada expone la red interna, y su caída deja a la sede sin correo ni plataformas del Estado. |
| ACT-23 | Conectividad de oficinas territoriales | 2 | 2 | 3 | 7 | Alto | Sin ella, jefaturas, tenencias y comisarías no pueden atender en línea ni acceder a las plataformas del Estado. |
| ACT-24 | Teléfonos móviles | 3 | 2 | 2 | 7 | Alto | Se usan para coordinar operativos y emergencias y pueden contener información de seguridad. |
| ACT-25 | Correo y almacenamiento en la nube | 3 | 2 | 3 | 8 | Alto | Concentra comunicaciones con información reservada y es el canal principal de coordinación, también en emergencias. |

Resultados de la clasificación ⚪:

- **4 activos críticos:** el servidor de directorio y archivos (ACT-04), la base de datos de atenciones y medidas de protección (ACT-07), el directorio de cuentas (ACT-12) y los expedientes de medidas de protección (ACT-14). Están encadenados: quien compromete las credenciales (ACT-12) o el servidor (ACT-04) llega a los expedientes de las personas protegidas (ACT-07 y ACT-14).
- **15 activos de nivel Alto, 5 de nivel Medio y 1 de nivel Bajo.** La alta proporción de activos críticos y altos refleja la naturaleza de la información que maneja una gobernación: seguridad ciudadana, protección de víctimas y recursos públicos.
- **La confidencialidad domina en la información sensible y la disponibilidad en la conectividad** (ACT-20, ACT-22 y ACT-23), de la que depende la atención en cantones y parroquias.

#### 1.5 Diagrama general del entorno tecnológico

![Diagrama general del entorno tecnológico de la Gobernación de Napo, réplica simulada](../evidencias/A1.5-diagrama-entorno.png)

El diagrama se elaboró como archivo editable de draw.io ([evidencias/A1.5-diagrama-entorno.drawio](../evidencias/A1.5-diagrama-entorno.drawio)), con exportaciones en SVG y PNG. Representa el entorno actual de la réplica 🟣 y marca con borde rojo discontinuo los controles y segmentos propuestos, que son juicio del analista ⚪. Los códigos ACT-01 a ACT-25 de cada elemento remiten al inventario de la sección 1.3. La situación inicial, sin controles propuestos y con los controles ausentes marcados con ✗, está en [evidencias/03_diagrama_general_entorno_inicial.md](../evidencias/03_diagrama_general_entorno_inicial.md) (Mermaid) y en [evidencias/03_diagrama_general_entorno_inicial.drawio](../evidencias/03_diagrama_general_entorno_inicial.drawio) (editable). Los elementos que exige la guía se representan así:

| Elemento exigido | Representación en el diagrama |
|---|---|
| Usuarios | Ciudadanía 🟢; 65 servidores públicos 🟢 en la sede y en territorio. |
| Áreas | Unidades del organigrama 🟢 y oficinas territoriales 🟢. |
| Red LAN | Switch núcleo y red cableada de la sede, hoy plana 🟣. |
| Red inalámbrica | Wi-Fi institucional con clave compartida 🟣 y red de invitados aislada propuesta ⚪. |
| Servidores | Directorio y archivos, aplicación y NAS de respaldo 🟣. |
| Base de datos | BD de atenciones ciudadanas y medidas de protección 🟢🟣. |
| Aplicación web | Portal institucional 🟢🟣 y plataformas del Estado 🟢. |
| Conexión a internet | Enlace de fibra en la sede e internet comercial o móvil en territorio 🟣. |
| Elementos de seguridad | Actuales 🟣: firewall perimetral y antivirus tradicional. Propuestos ⚪: segmentación VLAN, MFA, EDR, SIEM con Wazuh, respaldo 3-2-1, VPN, Wi-Fi de invitados aislada, y UPS con enlace móvil de respaldo en territorio. |

### Sección 2. Análisis de fundamentos, modelos y estándares de seguridad informática

#### 2.1 Conceptos básicos aplicados al escenario

Cada concepto se define con el glosario del NIST y se aplica a un activo del inventario (1.3) mediante un ejemplo concreto. Los ejemplos describen situaciones posibles en la réplica ⚪; no relatan incidentes ocurridos en la institución. Los roles se nombran por su cargo, sin datos de personas.

| Concepto | Definición | Ejemplo concreto en la Gobernación ⚪ | Activos |
|---|---|---|---|
| **Confidencialidad** | Preservar las restricciones autorizadas de acceso y divulgación de la información, incluida la protección de la privacidad (NIST, s. f.). | Un teniente político registra una medida administrativa de protección (la institución otorgó 166 en 2025 🟢; GPN, 2026c). Solo él y la unidad que la tramita deben poder leer el nombre y el domicilio de la persona protegida; si el expediente se reenvía por mensajería personal, la confidencialidad se pierde. | ACT-07, ACT-14 |
| **Integridad** | Proteger la información contra su modificación o destrucción indebida, lo que incluye su autenticidad y no repudio (NIST, s. f.). | Un permiso de funcionamiento (1.109 emitidos en 2025 🟢; GPN, 2026c) se registra en SITMINT con un horario y una categoría. Si alguien cambia la categoría después de aprobado, el cobro y el control del local dejan de corresponder a lo autorizado. | ACT-08, ACT-10, ACT-16 |
| **Disponibilidad** | Asegurar el acceso oportuno y confiable a la información y su uso (NIST, s. f.). | Durante una emergencia provincial, la Gobernación preside el Comité de Operaciones de Emergencias 🟢 (GPN, s. f.-b). Si un ransomware cifra el servidor de archivos esa noche, los oficios, los contactos y las actas del comité no estarán disponibles cuando más se necesitan. | ACT-04, ACT-06, ACT-25 |
| **Autenticación** | Verificar la identidad de un usuario, proceso o dispositivo, normalmente antes de permitirle el acceso a los recursos (NIST, s. f.). | Una funcionaria de una tenencia política abre el correo institucional desde un cibercafé. Con solo contraseña, cualquiera que la haya capturado entra igual que ella; con un segundo factor (aplicación en su teléfono), la contraseña robada no basta. | ACT-12, ACT-25 |
| **Autorización** | Derecho o permiso concedido a una entidad para acceder a un recurso del sistema (NIST, s. f.). | El analista de TI 🟢 (GPN, 2026a) administra el servidor de archivos, pero su rol no le autoriza a leer los expedientes de protección; un comisario solo debe ver los casos de su cantón. Autenticarse no equivale a estar autorizado. | ACT-04, ACT-14 |
| **Trazabilidad** | Requisito de que las acciones de una entidad puedan rastrearse de forma única hasta ella (NIST, s. f.). | Si aparece publicado un expediente de protección, el registro de accesos debe responder quién lo abrió, desde qué equipo y a qué hora. Con cuentas compartidas o sin registros, la pregunta no tiene respuesta. | ACT-04, ACT-12, ACT-14 |
| **No repudio** | Garantía de que ni el emisor ni el receptor puedan negar después haber procesado la información (NIST, s. f.). | La máxima autoridad firma electrónicamente una resolución (el portal enlaza el servicio de firma 🟢; GPN, s. f.-a). Si el dispositivo de firma lo custodia otra persona 🟣, la autora podría negar haberla firmado y la prueba perdería valor. | ACT-13, ACT-19 |
| **Continuidad de servicios** | Mantener la seguridad de la información durante una disrupción y la preparación de las TIC para la continuidad (ISO & IEC, 2022b, controles 5.29 y 5.30). | Una lluvia intensa corta la energía y el enlace de una jefatura política cantonal 🟣. Con un procedimiento alterno, la oficina atiende en formularios de papel y los digitaliza al volver el servicio, sin perder casos ni exponer datos. | ACT-02, ACT-23 |

#### 2.2 Relación con modelos y estándares de seguridad

Los cuatro marcos se usan de forma complementaria ⚪. ISO/IEC 27001 aporta el sistema de gestión, ISO/IEC 27002 el catálogo de controles y NIST CSF 2.0 los resultados esperados por función. CIS Controls v8 IG1 aporta el punto de partida técnico para una entidad con recursos limitados. Todos los números de control y de subcategoría citados se verificaron contra fuentes públicas el 19 de diciembre de 2026. Para NIST CSF 2.0 se usó el texto oficial (NIST, 2024, apéndice A) y para CIS v8 la tabla oficial de grupos de implementación (CIS, s. f.). Para ISO/IEC 27002:2022 se usó el listado público de los 93 controles, porque el texto de la norma es de pago. Los títulos de las normas ISO están traducidos al español por el analista a partir de la versión en inglés ⚪.

##### 2.2.1 ISO/IEC 27001:2022: cláusulas del SGSI

La norma define los requisitos para establecer, implementar, mantener y mejorar continuamente un sistema de gestión de seguridad de la información (SGSI) basado en la gestión de riesgos (ISO & IEC, 2022c). Las cláusulas 4 a 10 son obligatorias; el Anexo A lista los 93 controles. El alcance propuesto ⚪ comprende la atención ciudadana, las medidas de protección, los permisos y la recaudación, y la gestión documental, en la sede de Tena y en las oficinas territoriales.

| Cláusula | Requisito | Aplicación al caso ⚪ | Evidencia en este proyecto |
|---|---|---|---|
| 4.1 | Comprensión de la organización y de su contexto | Misión de seguridad ciudadana y gobernabilidad, despliegue territorial y un solo puesto de TI. | 1.1 y 1.2 |
| 4.2 | Necesidades y expectativas de las partes interesadas | Ciudadanía, personas protegidas, Ministerio de Gobierno, MINTEL (EGSI) y la autoridad de protección de datos (LOPDP). | 1.2 y 2.2.5 |
| 4.3 | Determinación del alcance del SGSI | Alcance propuesto descrito arriba. | 2.2.1 |
| 5.1 y 5.2 | Liderazgo y compromiso; política de seguridad de la información | La máxima autoridad aprueba la política general y asigna recursos. | Política propuesta en 2.2.5 |
| 5.3 | Roles, responsabilidades y autoridades en la organización | Designar un responsable de seguridad de la información y un delegado de protección de datos, distintos del analista que opera la plataforma. | 2.2.5 |
| 6.1.2 | Evaluación de riesgos de seguridad de la información | Método P × I con criterios de aceptación definidos. | 3.3 |
| 6.1.3 | Tratamiento de riesgos y declaración de aplicabilidad | Selección de controles del Anexo A para cada riesgo y justificación de los elegidos. | 2.4, 2.5 y 3.4 |
| 6.2 | Objetivos de seguridad de la información y planificación para lograrlos | Por ejemplo: MFA en el 100 % de las cuentas de correo en tres meses ⚪. | 3.4 |
| 7.2 y 7.3 | Competencia; concienciación | Capacitación antiphishing anual y en la inducción del personal nuevo. | Medida M08 (2.3) |
| 7.5 | Información documentada | Inventario, matriz de riesgos, políticas y procedimientos bajo control de versiones. | Evidencias de la entrega |
| 8.1, 8.2 y 8.3 | Planificación y control operacional; evaluación y tratamiento de riesgos a intervalos planificados | Repetir la evaluación cada año o ante cambios relevantes, como un sistema nuevo. | 3.3 y 3.4 |
| 9.1, 9.2 y 9.3 | Seguimiento y medición; auditoría interna; revisión por la dirección | Indicadores de respaldos probados y cuentas con MFA, y revisión semestral por la autoridad. | Propuesta de la entrega 4 |
| 10.1 y 10.2 | Mejora continua; no conformidad y acción correctiva | Cada incidente o hallazgo genera una acción correctiva con responsable y plazo. | Propuesta de la entrega 4 |

##### 2.2.2 ISO/IEC 27002:2022: controles aplicados

La norma ofrece la guía de implementación de los 93 controles, agrupados en cuatro temas: organizacionales (5.1 a 5.37; 37 controles), de personas (6.1 a 6.8; 8), físicos (7.1 a 7.14; 14) y tecnológicos (8.1 a 8.34; 34) (ISO & IEC, 2022b). La tabla lista los controles que este trabajo asigna al caso ⚪.

| Control | Título | Tema | Dónde se aplica en el caso |
|---|---|---|---|
| 5.1 | Políticas de seguridad de la información | Organizacional | Política general (2.2.5) |
| 5.9 | Inventario de información y otros activos asociados | Organizacional | Inventario ACT-01 a ACT-25 (1.3) |
| 5.12 | Clasificación de la información | Organizacional | Clasificación CID (1.4); M08; R05 |
| 5.14 | Transferencia de información | Organizacional | Correo y mensajería: M07, M08; R05, R06 |
| 5.15 | Control de acceso | Organizacional | M04; R03 |
| 5.17 | Información de autenticación | Organizacional | M03; R01, R14 |
| 5.18 | Derechos de acceso | Organizacional | Altas, bajas y revisión de permisos: M04 |
| 5.23 | Seguridad de la información en el uso de servicios en la nube | Organizacional | Correo y almacenamiento en la nube (ACT-25) |
| 5.24 | Planificación y preparación de la gestión de incidentes | Organizacional | Política de gestión de incidentes (2.2.5) |
| 5.29 y 5.30 | Seguridad durante una disrupción; preparación de las TIC para la continuidad | Organizacional | Continuidad territorial (2.1); R12 |
| 5.34 | Privacidad y protección de la información personal identificable | Organizacional | ACT-07, ACT-14, ACT-17, ACT-18; LOPDP |
| 6.3 | Concienciación, educación y formación en seguridad de la información | Personas | M08; R01, R05, R06 |
| 7.1, 7.2 y 7.3 | Perímetros de seguridad física; entrada física; seguridad de oficinas, salas e instalaciones | Físico | M01 |
| 7.7 | Escritorio y pantalla limpios | Físico | M02; R16 |
| 7.8, 7.11 y 7.13 | Ubicación y protección de equipos; servicios de suministro; mantenimiento de equipos | Físico | M02; R12, R19 |
| 8.1 | Dispositivos finales de usuario | Tecnológico | M02; ACT-01, ACT-02, ACT-24 |
| 8.2 y 8.3 | Derechos de acceso privilegiado; restricción del acceso a la información | Tecnológico | M04; R03, R11 |
| 8.5 | Autenticación segura | Tecnológico | M03; R01 |
| 8.7 | Protección contra el malware | Tecnológico | M06; R02, R11 |
| 8.8 | Gestión de vulnerabilidades técnicas | Tecnológico | M06; R02, R08 |
| 8.9 | Gestión de la configuración | Tecnológico | Endurecimiento del portal y de los servidores; R08 |
| 8.13 | Copias de seguridad de la información | Tecnológico | M05; R02, R07 |
| 8.14 | Redundancia de las instalaciones de procesamiento de la información | Tecnológico | Enlace de respaldo territorial; R12 |
| 8.15, 8.16 y 8.17 | Registro de eventos; actividades de monitoreo; sincronización de relojes | Tecnológico | M10; R03 |
| 8.19 | Instalación de software en sistemas operativos | Tecnológico | M06 |
| 8.20 y 8.22 | Seguridad de las redes; segregación de redes | Tecnológico | M09; R09, R10 |
| 8.23 | Filtrado web | Tecnológico | Filtrado DNS: M07 |
| 8.24 | Uso de criptografía | Tecnológico | Cifrado de portátiles y respaldos (M02, M05); firma electrónica (R14) |
| 8.28 y 8.29 | Codificación segura; pruebas de seguridad en el desarrollo y la aceptación | Tecnológico | R04 (se profundiza en las entregas 2 y 3) |

##### 2.2.3 NIST CSF 2.0: funciones y subcategorías

El marco organiza los resultados de ciberseguridad en seis funciones: Gobernar (GV), Identificar (ID), Proteger (PR), Detectar (DE), Responder (RS) y Recuperar (RC). Cada función se divide en categorías y subcategorías con identificador propio (NIST, 2024). El resultado oficial se resume en español ⚪.

| Función | Subcategoría | Resultado esperado (resumen) | Aplicación al caso ⚪ |
|---|---|---|---|
| Gobernar | GV.OC-03 | Se comprenden y gestionan los requisitos legales, regulatorios y contractuales de ciberseguridad, incluidas la privacidad y las libertades civiles. | Cumplimiento del EGSI y de la LOPDP. |
| Gobernar | GV.PO-01 | Se establece, comunica y hace cumplir la política de gestión de riesgos de ciberseguridad. | Política general aprobada por la máxima autoridad. |
| Gobernar | GV.RR-02 | Se establecen y comunican los roles, responsabilidades y autoridades de la gestión de riesgos. | Responsable de seguridad y delegado de protección de datos. |
| Identificar | ID.AM-01 y ID.AM-02 | Se mantienen inventarios de hardware y de software, servicios y sistemas. | Inventario de activos (1.3). |
| Identificar | ID.AM-05 | Los activos se priorizan según su clasificación, criticidad, recursos e impacto en la misión. | Clasificación CID (1.4). |
| Identificar | ID.RA-01 y ID.RA-03 | Se identifican y registran las vulnerabilidades de los activos y las amenazas internas y externas. | Amenazas (3.1) y vulnerabilidades de la réplica (2.4). |
| Proteger | PR.AA-01 | Se gestionan las identidades y credenciales de usuarios, servicios y hardware autorizados. | Directorio de cuentas (ACT-12); M04. |
| Proteger | PR.AA-03 | Se autentican los usuarios, servicios y hardware. | MFA: M03. |
| Proteger | PR.AA-05 | Los permisos se definen, gestionan y revisan con mínimo privilegio y separación de funciones. | M04; R03, R15. |
| Proteger | PR.AA-06 | Se gestiona, monitorea y hace cumplir el acceso físico a los activos según el riesgo. | M01. |
| Proteger | PR.AT-01 | El personal recibe concienciación y formación para realizar tareas generales con atención a los riesgos. | M08. |
| Proteger | PR.DS-01 y PR.DS-02 | Se protegen la confidencialidad, integridad y disponibilidad de los datos en reposo y en tránsito. | Cifrado de portátiles y respaldos; TLS en correo y portal. |
| Proteger | PR.DS-11 | Se crean, protegen, mantienen y prueban copias de seguridad de los datos. | M05. |
| Proteger | PR.PS-01 | Se establecen y aplican prácticas de gestión de la configuración. | Configuración base de equipos y servidores. |
| Proteger | PR.PS-02 | El software se mantiene, reemplaza y retira según el riesgo. | Parches: M06. |
| Proteger | PR.PS-04 | Se generan registros y se ponen a disposición para el monitoreo continuo. | M10. |
| Proteger | PR.PS-06 | Se integran prácticas de desarrollo seguro en el ciclo de vida del software. | Sistema local de atenciones (R04). |
| Proteger | PR.IR-01 | Las redes y entornos se protegen contra el acceso lógico no autorizado. | Segmentación: M09. |
| Proteger | PR.IR-02 | Los activos tecnológicos se protegen contra amenazas ambientales. | UPS y protección eléctrica: M02. |
| Proteger | PR.IR-03 | Se implementan mecanismos para lograr la resiliencia en situaciones normales y adversas. | Enlace de respaldo territorial; R12. |
| Detectar | DE.CM-01 | Se monitorean las redes y los servicios de red para encontrar eventos potencialmente adversos. | Registros del firewall y del correo: M10. |
| Detectar | DE.CM-03 | Se monitorean la actividad del personal y el uso de la tecnología. | Accesos a expedientes de protección: M10; R03. |
| Detectar | DE.CM-09 | Se monitorean el hardware, el software, los entornos de ejecución y sus datos. | Antimalware con consola central: M06. |
| Responder | RS.MA-01 | El plan de respuesta se ejecuta en coordinación con terceros cuando se declara un incidente. | Escalamiento al Ministerio de Gobierno y a las autoridades. |
| Recuperar | RC.RP-01 | La parte de recuperación del plan de respuesta se ejecuta una vez iniciada. | Orden de restauración: expedientes, correo y archivos. |
| Recuperar | RC.RP-03 | Se verifica la integridad de los respaldos antes de usarlos para restaurar. | Pruebas de restauración trimestrales: M05. |

##### 2.2.4 CIS Controls v8, grupo de implementación 1 (IG1)

CIS Controls v8 contiene 18 controles y 153 salvaguardas, repartidas en tres grupos de implementación. El IG1 reúne 56 salvaguardas y la organización CIS lo define como la higiene cibernética esencial para entidades con experiencia limitada en ciberseguridad (CIS, 2021, s. f.). Es el nivel adecuado ⚪ para una institución con un solo puesto de TI 🟢 (GPN, 2026a). Las salvaguardas del IG1 que adopta el caso son:

| Control CIS v8 | Salvaguardas IG1 adoptadas | Aplicación al caso ⚪ |
|---|---|---|
| 1. Inventario y control de activos empresariales | 1.1 Inventario detallado de activos | Inventario (1.3). |
| 2. Inventario y control de activos de software | 2.1 Inventario de software; 2.2 Software autorizado con soporte vigente | M06. |
| 3. Protección de datos | 3.3 Listas de control de acceso a datos; 3.6 Cifrado de datos en dispositivos de usuario final | M02 y M04; R03. |
| 4. Configuración segura de activos y software | 4.1 Proceso de configuración segura; 4.3 Bloqueo automático de sesión; 4.7 Gestión de cuentas predeterminadas | M02 y M06. |
| 5. Gestión de cuentas | 5.1 Inventario de cuentas; 5.2 Contraseñas únicas; 5.3 Desactivar cuentas inactivas; 5.4 Privilegios de administrador en cuentas dedicadas | M04; R11. |
| 6. Gestión del control de acceso | 6.1 y 6.2 Procesos de concesión y revocación de acceso; 6.3, 6.4 y 6.5 MFA en aplicaciones expuestas, acceso remoto y acceso administrativo | M03 y M04; R01. |
| 7. Gestión continua de vulnerabilidades | 7.1 Proceso de gestión de vulnerabilidades; 7.3 y 7.4 Parches automáticos de sistema operativo y de aplicaciones | M06; R02, R08. |
| 8. Gestión de registros de auditoría | 8.1 Proceso de gestión de registros; 8.2 Recolección de registros; 8.3 Almacenamiento suficiente | M10. |
| 9. Protección del correo y del navegador | 9.1 Navegadores y clientes de correo con soporte; 9.2 Servicios de filtrado DNS | M07. |
| 10. Defensas contra malware | 10.1 Software antimalware; 10.2 Actualización automática de firmas; 10.3 Desactivar la ejecución automática de medios extraíbles | M06; R02, R11. |
| 11. Recuperación de datos | 11.1 Proceso de recuperación; 11.2 Respaldos automáticos; 11.3 Protección de los datos de recuperación; 11.4 Instancia aislada de los datos de recuperación | M05; R02, R07. |
| 12. Gestión de la infraestructura de red | 12.1 Infraestructura de red actualizada | M09. |
| 14. Concienciación y formación | 14.1 Programa de concienciación; 14.2 Reconocer la ingeniería social; 14.4 Manejo de datos; 14.6 Reconocer y reportar incidentes | M08; R01, R05, R06. |
| 15. Gestión de proveedores de servicios | 15.1 Inventario de proveedores de servicios | Proveedor de correo en la nube y de enlace. |
| 17. Gestión de la respuesta a incidentes | 17.1 Personal designado; 17.2 Contactos para reportar; 17.3 Proceso de reporte de incidentes | Política de gestión de incidentes (2.2.5). |

**Salvaguardas fuera del IG1 que el caso también necesita ⚪.** Algunos riesgos críticos exigen medidas que CIS ubica en el IG2 o en el IG3, según la tabla oficial (CIS, s. f.): 9.5 *Implementar DMARC* (IG2), 12.2 *Arquitectura de red segura* (IG2), 8.4 *Sincronización de la hora* (IG2), 8.9 *Centralizar los registros de auditoría* (IG2), 16.1 *Proceso de desarrollo seguro de aplicaciones* (IG2) y 13.10 *Filtrado en la capa de aplicación* (IG3). Se incorporan porque cierran brechas de riesgos críticos o altos (R03, R04, R06, R08 y R10) y su costo es bajo si se usan funciones ya incluidas en los equipos o software libre. Se señalan aparte para no presentarlas como parte del IG1.

##### 2.2.5 Gestión de riesgos, marco nacional y políticas internas

**Buenas prácticas de gestión de riesgos.** La norma ISO/IEC 27005:2022 orienta el proceso: establecer el contexto, identificar los riesgos con un enfoque basado en activos o en eventos, analizarlos según su probabilidad y sus consecuencias, evaluarlos frente a criterios de aceptación, tratarlos y darles seguimiento. Las opciones de tratamiento son modificar (mitigar), retener (aceptar), evitar o compartir el riesgo (ISO & IEC, 2022a). Este trabajo aplica el enfoque basado en activos: del inventario (1.3) se derivan las amenazas (3.1) y la matriz de riesgos (3.3) ⚪.

**Marco nacional y políticas internas.** En Ecuador, el Esquema Gubernamental de Seguridad de la Información (EGSI) fue expedido por el MINTEL mediante el Acuerdo Ministerial MINTEL-MINTEL-2024-0003 como el mecanismo para implementar el sistema de gestión de seguridad de la información en el sector público, y es de implementación obligatoria para las entidades, organismos e instituciones públicas (MINTEL, 2024, arts. 1 y 2). El anexo lo identifica como versión 3.0, basada en las normas NTE INEN ISO/IEC 27001 (sistema de gestión), 27005 junto con la metodología MAGERIT (riesgos) y 27002 (controles) (MINTEL, 2024). El Acuerdo MINTEL-MINTEL-2026-0008 reformó después el artículo 8, sobre el oficial de seguridad de la información, y sustituyó los anexos (MINTEL, 2026). Por su parte, la LOPDP (2021) regula el tratamiento de datos personales, incluidos los datos sensibles, y prevé la figura del delegado de protección de datos personales. Sobre ese marco se propone el siguiente conjunto mínimo de políticas internas ⚪:

| Política propuesta ⚪ | Contenido mínimo | Activos que protege |
|---|---|---|
| Política general de seguridad de la información | Compromiso de la máxima autoridad, roles, responsabilidades y revisión anual. | Todos |
| Clasificación y manejo de la información | Niveles pública, interna y reservada; etiquetado y canales permitidos para cada nivel. | ACT-14, ACT-15, ACT-17, ACT-19 |
| Control de acceso y contraseñas | Mínimo privilegio, MFA, revisión semestral de permisos y baja inmediata de cuentas. | ACT-04, ACT-07, ACT-12 |
| Protección de datos personales | Bases legales del tratamiento, derechos de los titulares, delegado de protección de datos y notificación de vulneraciones. | ACT-07, ACT-14, ACT-17, ACT-18 |
| Respaldo y recuperación | Regla 3-2-1, pruebas de restauración y responsables. | ACT-04, ACT-06, ACT-07 |
| Gestión de incidentes | Reporte, clasificación, escalamiento y lecciones aprendidas. | Todos |
| Dispositivos móviles y mensajería | Canales institucionales, bloqueo y borrado remoto. | ACT-15, ACT-24 |
| Uso aceptable y escritorio limpio | Uso de equipos, internet, impresión y documentos en papel. | ACT-01, ACT-02, ACT-03, ACT-19 |

#### 2.3 Medidas de seguridad física y lógica aplicables

**Criterio presupuestario.** La Gobernación tuvo un presupuesto asignado de USD 1.089.142,17 en 2025 🟢 (GPN, 2026c; GPN, 2026d) y cuenta con un solo puesto de analista de TI 🟢 (GPN, 2026a). Con esos recursos, se priorizan medidas que usan funciones ya disponibles en los equipos y servicios supuestos de la réplica 🟣, software libre o compras puntuales de bajo monto ⚪. No se estiman montos en dólares porque no hay cotizaciones públicas; el costo y el esfuerzo se valoran en escala cualitativa ⚪:

- **Costo.** *Bajo:* configuración de lo existente o software libre. *Medio:* compra puntual de equipos o licencias. *Alto:* contratación de servicios o infraestructura nueva.
- **Esfuerzo.** *Bajo:* menos de una semana del analista. *Medio:* de una semana a un mes. *Alto:* más de un mes o con participación de varias unidades.

| N.º | Medida | Tipo | Aplicación en el caso ⚪ | Costo ⚪ | Esfuerzo ⚪ | ISO/IEC 27002:2022 | CIS v8 IG1 | NIST CSF 2.0 |
|---|---|---|---|---|---|---|---|---|
| M01 | Control de acceso físico al cuarto de servidores | Física | Puerta con cerradura y llave bajo custodia de la Unidad de TI, registro de ingresos y visitas acompañadas. | Bajo | Bajo | 7.1, 7.2, 7.3 | Sin equivalente: CIS v8 no cubre la seguridad física | PR.AA-06 |
| M02 | Protección de equipos y puestos de trabajo | Física y lógica | UPS en el cuarto de servidores y en las oficinas territoriales, mantenimiento preventivo, bloqueo automático de sesión, cifrado de disco en portátiles y escritorio limpio. | Medio | Medio | 7.7, 7.8, 7.11, 7.13, 8.1, 8.24 | 3.6, 4.3 | PR.IR-02, PR.DS-01 |
| M03 | Autenticación multifactor (MFA) | Lógica | Segundo factor por aplicación móvil en el correo en la nube, el acceso remoto y las cuentas administrativas. | Bajo | Bajo | 5.17, 8.5 | 6.3, 6.4, 6.5 | PR.AA-03 |
| M04 | Gestión de cuentas y mínimo privilegio | Lógica | Inventario de cuentas, altas y bajas ligadas a Talento Humano, cuentas de administrador separadas, carpetas de expedientes por rol y revisión semestral de permisos. | Bajo | Medio | 5.15, 5.18, 8.2, 8.3 | 3.3, 5.1, 5.2, 5.3, 5.4, 6.1, 6.2 | PR.AA-01, PR.AA-05 |
| M05 | Respaldo 3-2-1 con copia aislada | Lógica | Copia diaria automática en el NAS, copia semanal cifrada fuera de la sede y una copia fuera de línea o inmutable, con pruebas de restauración trimestrales. | Medio | Medio | 8.13, 8.24 | 11.1, 11.2, 11.3, 11.4 | PR.DS-11, RC.RP-03 |
| M06 | Antimalware gestionado y parches | Lógica | Antimalware con consola central y firmas automáticas, autoarranque deshabilitado, inventario de software y parches mensuales de sistemas, navegadores y gestor de contenidos. | Bajo | Medio | 8.7, 8.8, 8.19 | 2.1, 2.2, 7.1, 7.3, 7.4, 10.1, 10.2, 10.3 | PR.PS-02, DE.CM-09, ID.RA-01 |
| M07 | Protección del correo institucional | Lógica | SPF, DKIM y DMARC en el dominio, filtrado antiphishing del proveedor y filtrado DNS. | Bajo | Bajo | 5.14, 8.23 | 9.1, 9.2 (DMARC es la 9.5, IG2) | PR.DS-02, DE.CM-01 |
| M08 | Concienciación y manejo de información sensible | Organizativa | Capacitación anual y en la inducción, simulacros de phishing, clasificación de la información y canal institucional cifrado para coordinar operativos. | Bajo | Medio | 5.12, 5.14, 6.3 | 14.1, 14.2, 14.4, 14.6 | PR.AT-01 |
| M09 | Segmentación de la red cableada e inalámbrica | Lógica | VLAN para servidores, personal, Intendencia y Comisaría, y Wi-Fi de invitados aislada, con listas de control de acceso y firmware actualizado. | Bajo | Medio | 8.20, 8.22 | 12.1 (la arquitectura segura es la 12.2, IG2) | PR.IR-01 |
| M10 | Registro y monitoreo centralizado | Lógica | Registros de inicios de sesión, accesos a expedientes y cambios de configuración, centralizados con una herramienta libre como Wazuh, y relojes sincronizados. | Bajo | Alto | 8.15, 8.16, 8.17 | 8.1, 8.2, 8.3 (centralización 8.9 y hora 8.4, IG2) | PR.PS-04, DE.CM-01, DE.CM-03 |

Ocho de las diez medidas tienen costo bajo y solo dos requieren compras (UPS, discos y medios de respaldo) ⚪. El recurso más escaso es el tiempo del analista; por eso la sección 2.5 ordena las medidas por la brecha que cierran.

#### 2.4 Tabla relacional de activo, amenaza, vulnerabilidad, impacto y control

La tabla sigue la cadena Activo → Amenaza → Vulnerabilidad → Impacto → Control → NIST CSF 2.0 → Origen para doce activos, entre ellos los cuatro críticos. La amenaza remite al riesgo de la matriz (3.3). Las vulnerabilidades son supuestas para la réplica 🟣 y el código G remite al registro de procedencia. Los impactos y los controles son juicio del analista ⚪. Los controles de CIS v8 son del IG1, salvo los que se marcan con su grupo.

| Activo | Amenaza | Vulnerabilidad 🟣 | Impacto ⚪ | Control ISO/IEC 27002 / CIS v8 ⚪ | NIST CSF 2.0 | Origen |
|---|---|---|---|---|---|---|
| ACT-12 Directorio de cuentas y credenciales | R01 Robo de credenciales por phishing | Autenticación solo con contraseña y baja concienciación del personal. | Acceso de terceros al correo y a los archivos; suplantación de autoridades. | MFA y concienciación. ISO 5.17, 8.5, 6.3 / CIS 6.3, 6.5, 14.2 | PR.AA-03, PR.AT-01 | Activo 🟣 (G10); vulnerabilidad 🟣 (G20) |
| ACT-04 Servidor de directorio y archivos | R02 Ransomware | Antivirus sin EDR, parches atrasados y respaldos accesibles desde la red. | Paralización de la sede y extorsión con datos sensibles. | Antimalware gestionado, parches y respaldo aislado. ISO 8.7, 8.8, 8.13 / CIS 10.1, 7.3, 11.4 | DE.CM-09, PR.PS-02, PR.DS-11 | Activo 🟣 (G04); vulnerabilidad 🟣 (G22, G23) |
| ACT-14 Expedientes de medidas de protección | R03 Acceso no autorizado por un usuario interno | Permisos amplios en carpetas compartidas y sin registro de accesos. | Riesgo para la integridad de las personas protegidas e incumplimiento de la LOPDP. | Mínimo privilegio y registro de accesos. ISO 5.15, 8.3, 8.15 / CIS 3.3, 6.1, 8.2 | PR.AA-05, DE.CM-03 | Activo 🟢 (GPN, 2026c); vulnerabilidad 🟣 (G24) |
| ACT-07 BD de atenciones y medidas de protección | R04 Inyección SQL | Sistema local sin consultas parametrizadas ni validación de entradas. | Extracción o alteración masiva de datos personales. | Codificación segura, cuenta de base de datos con mínimo privilegio y pruebas. ISO 8.28, 8.29, 8.2 / CIS 16.1 (IG2), 5.4 | PR.PS-06, PR.AA-05 | Activo 🟢🟣 (GPN, 2026c; G07); vulnerabilidad 🟣 (G25) |
| ACT-15 Información de seguridad ciudadana | R05 Ingeniería social y fuga por mensajería | Coordinación por aplicaciones personales sin clasificar la información. | Compromiso de operativos y riesgo para el personal y la ciudadanía. | Clasificación, canal institucional cifrado y formación. ISO 5.12, 5.14, 6.3 / CIS 14.2, 14.4 | PR.AT-01, PR.DS-02 | Activo 🟢 (GPN, 2026c); vulnerabilidad 🟣 (G26) |
| ACT-25 Correo y almacenamiento en la nube | R06 Suplantación de autoridades por correo | Sin SPF, DKIM ni DMARC y sin verificación de solicitudes inusuales. | Fraude, desinformación y robo de credenciales. | Autenticación del dominio y verificación por un segundo canal. ISO 5.14, 6.3 / CIS 9.5 (IG2), 14.2 | PR.DS-02, PR.AT-01 | Activo 🟢🟣 (GPN, 2026d; G19); vulnerabilidad 🟣 (G21) |
| ACT-06 NAS de respaldo | R07 Pérdida de información | Respaldos sin pruebas de restauración ni copia fuera de la sede. | Pérdida definitiva de expedientes y documentos. | Pruebas de restauración y copia externa cifrada. ISO 8.13 / CIS 11.1, 11.3, 11.4 | PR.DS-11, RC.RP-03 | Activo 🟣 (G06); vulnerabilidad 🟣 (G23) |
| ACT-09 Portal web institucional | R08 Ataque al servicio web | Componentes del gestor de contenidos sin actualizar y sin firewall de aplicaciones web. | Desinformación, daño reputacional e incumplimiento de la transparencia. | Parches, configuración segura y filtrado de aplicación. ISO 8.8, 8.9 / CIS 7.4, 2.2, 13.10 (IG3) | PR.PS-02, PR.PS-01 | Activo 🟢🟣 (GPN, s. f.-a; G09); vulnerabilidad 🟣 (G25) |
| ACT-21 Red inalámbrica | R09 Interceptación de tráfico | WPA2 con clave compartida y red de invitados sin aislamiento. | Captura de credenciales y acceso a la red interna. | WPA3 o 802.1X y red de invitados aislada. ISO 8.20, 8.22 / CIS 12.1, 12.2 (IG2) | PR.IR-01, PR.DS-02 | Activo 🟣 (G15); vulnerabilidad 🟣 (G15) |
| ACT-20 Red LAN de la sede | R10 Movimiento lateral | Red plana sin segmentación. | Propagación de malware hasta los servidores. | VLAN y listas de control de acceso. ISO 8.22 / CIS 12.2 (IG2), 4.2 | PR.IR-01 | Activo 🟣 (G14); vulnerabilidad 🟣 (G14) |
| ACT-23 Conectividad de oficinas territoriales | R12 Interrupción del servicio | Enlace único, sin respaldo ni UPS. | Suspensión de la atención en cantones y parroquias. | Enlace móvil de respaldo, UPS y procedimiento manual. ISO 7.11, 8.14, 5.29 / CIS sin salvaguarda equivalente | PR.IR-02, PR.IR-03 | Activo 🟢🟣 (GPN, 2026a; G17); vulnerabilidad 🟣 (G17) |
| ACT-13 Certificados de firma electrónica | R14 Uso indebido de un certificado | Dispositivos de firma con custodia compartida. | Documentos oficiales firmados sin autorización; no repudio comprometido. | Custodia personal y revocación inmediata. ISO 5.17, 8.24 / CIS 5.2, 6.2 | PR.AA-01 | Activo 🟢🟣 (GPN, s. f.-a; G11); vulnerabilidad 🟣 (G11) |

Evidencia: [evidencias/A2.4-tabla-activo-control.xlsx](../evidencias/A2.4-tabla-activo-control.xlsx).

#### 2.5 Justificación de controles prioritarios

Para cada riesgo de mayor prioridad (R01 a R06: los tres críticos, de nivel 16 o más, y los tres altos de nivel 15 con impacto catastrófico sobre personas, según la matriz 3.3) se explica por qué se elige un control y no otro. Se comparan tres criterios: el costo, el esfuerzo del único analista de TI y la brecha que cierra. Las valoraciones son juicio del analista ⚪, con la escala de costo y esfuerzo de la sección 2.3.

| Riesgo (nivel) | Control elegido | Alternativa descartada o aplazada | Costo / esfuerzo ⚪ | Brecha que cierra ⚪ |
|---|---|---|---|---|
| R01 Phishing y robo de credenciales (20) | MFA en correo, acceso remoto y cuentas administrativas (ISO 5.17, 8.5; CIS 6.3, 6.4, 6.5; CSF PR.AA-03) | Solo capacitación, o una plataforma comercial de gestión de identidades | Bajo / Bajo | Una contraseña robada deja de bastar para entrar. La capacitación reduce los clics, pero no evita el acceso cuando alguien cae; una plataforma comercial cuesta más y supera la capacidad de un solo analista. La capacitación se mantiene como complemento (M08). |
| R02 Ransomware (20) | Respaldo 3-2-1 con copia aislada, más antimalware gestionado y parches (ISO 8.13, 8.7, 8.8; CIS 11.4, 10.1, 7.3; CSF PR.DS-11, DE.CM-09) | EDR comercial con monitoreo las 24 horas o un centro de operaciones de seguridad contratado | Medio / Medio | La copia aislada garantiza la recuperación aunque el ataque tenga éxito, que es la brecha mayor: hoy los respaldos están en la misma red. Un EDR con monitoreo continuo detecta mejor, pero su costo recurrente es alto y, sin respaldo aislado, un fallo de detección sigue siendo catastrófico. Queda como evolución para la entrega 4. |
| R03 Acceso interno a expedientes de protección (15) | Carpetas por rol con mínimo privilegio y registro de accesos (ISO 5.15, 8.3, 8.15; CIS 3.3, 6.1, 8.2; CSF PR.AA-05, DE.CM-03) | Cifrado de los expedientes como medida principal, o una herramienta de prevención de fuga de datos (DLP, CIS 3.13, IG3) | Bajo / Medio | El cifrado no protege de un usuario autorizado que abre el archivo, que es justamente la amenaza interna. Restringir quién accede y registrar cada apertura actúa sobre esa amenaza y permite la trazabilidad. La DLP es costosa y pertenece al IG3. |
| R04 Inyección SQL en la base de atenciones (15) | Consultas parametrizadas y cuenta de base de datos con mínimo privilegio (ISO 8.28, 8.2; CIS 16.1 [IG2], 5.4; CSF PR.PS-06) | Firewall de aplicaciones web como única defensa (CIS 13.10, IG3) | Bajo / Medio | Corregir el código elimina la causa; un firewall de aplicaciones solo filtra patrones conocidos y puede evadirse. La cuenta con mínimo privilegio limita el daño si queda una falla. El firewall se evalúa en la entrega 2 como capa adicional. |
| R05 Fuga de información de seguridad por mensajería (15) | Clasificación de la información, canal institucional cifrado y formación (ISO 5.12, 5.14, 6.3; CIS 14.2, 14.4; CSF PR.AT-01) | Gestión de dispositivos móviles (MDM) en todos los teléfonos o prohibir la mensajería | Bajo / Medio | El problema es de práctica, no de tecnología: se usan aplicaciones personales porque no hay un canal ni una regla clara. Prohibir sin alternativa empuja a canales peores, y el MDM no aplica a teléfonos personales y supera el presupuesto. El MDM se limita a los teléfonos institucionales. |
| R06 Suplantación de autoridades por correo (16) | SPF, DKIM y DMARC, más verificación por un segundo canal (ISO 5.14, 6.3; CIS 9.5 [IG2], 14.2; CSF PR.DS-02) | Pasarela comercial de seguridad de correo | Bajo / Bajo | Es el riesgo crítico más barato de tratar: son registros DNS del dominio y un procedimiento escrito. DMARC impide que terceros envíen correo con el dominio institucional; la pasarela comercial añade costo sin cerrar esa brecha específica. Se adopta aunque DMARC esté en el IG2, por su costo casi nulo. |

En conjunto, los seis controles prioritarios usan funciones ya disponibles o software libre, con una sola inversión relevante: los medios de respaldo de R02 ⚪. Las alternativas descartadas no se rechazan para siempre: se reevaluarán en la propuesta integral de la entrega 4.

### Sección 3. Gestión del riesgo, amenazas y vulnerabilidades

#### 3.1 Amenazas internas y externas

El panorama de amenazas de la Agencia de la Unión Europea para la Ciberseguridad ubica el ransomware, el malware, la ingeniería social y las amenazas contra los datos y contra la disponibilidad entre las principales amenazas actuales (ENISA, 2024). El informe de Verizon (2025) sitúa el abuso de credenciales y el factor humano entre los patrones más frecuentes de las brechas analizadas. Sobre esa base se identifican las once amenazas de la guía y una adicional propia del entorno amazónico. Los escenarios son hipótesis sobre la réplica ⚪: no describen incidentes ocurridos en la institución.

| N.º | Amenaza | Origen | Cómo podría materializarse en el caso ⚪ | Activos expuestos | Perfil probable (3.2) | Riesgos (3.3) |
|---|---|---|---|---|---|---|
| T01 | Malware, incluido ransomware | Externa | Un adjunto malicioso abierto en la sede cifra el servidor de archivos y el NAS conectado a la misma red. | ACT-01, ACT-02, ACT-04, ACT-06, ACT-07 | Ciberdelincuente | R02, R11 |
| T02 | Phishing | Externa | Un mensaje que suplanta al Ministerio de Gobierno pide "validar la cuenta" en una página falsa. | ACT-12, ACT-25 | Ciberdelincuente, bot automatizado | R01, R06 |
| T03 | Accesos no autorizados | Interna y externa | Cuentas de exservidores sin dar de baja o carpetas compartidas sin control por rol permiten abrir expedientes ajenos. | ACT-04, ACT-12, ACT-14, ACT-18, ACT-20 | Usuario interno malintencionado | R03, R10, R18 |
| T04 | Pérdida de información | Interna y ambiental | Falla del NAS o borrado accidental sin una copia probada para restaurar. | ACT-04, ACT-06, ACT-14, ACT-19 | Usuario interno negligente | R07 |
| T05 | Robo de credenciales | Externa | Contraseñas capturadas por phishing o en una red Wi-Fi pública y reutilizadas en el correo; dispositivos de firma en manos de terceros. | ACT-12, ACT-13, ACT-25 | Ciberdelincuente, actor oportunista | R01, R14 |
| T06 | Ingeniería social | Externa | Una llamada que se hace pasar por una autoridad pide por mensajería los datos de un operativo o de un caso de protección. | ACT-14, ACT-15, ACT-24 | Ciberdelincuente, competidor desleal | R05, R06 |
| T07 | Errores humanos | Interna | Envío de un expediente al destinatario equivocado, registro incorrecto de la recaudación o documentos olvidados en la impresora. | ACT-03, ACT-10, ACT-14, ACT-16, ACT-19 | Usuario interno negligente | R13, R15, R16 |
| T08 | Fallas de configuración | Interna | Red plana, Wi-Fi con clave compartida y componentes del portal sin endurecer. | ACT-09, ACT-20, ACT-21, ACT-22 | Atacante externo, actor oportunista | R08, R09, R10 |
| T09 | Ataques a servicios web | Externa | Desfiguración del portal por un componente desactualizado del gestor de contenidos, o saturación por tráfico automatizado. | ACT-09 | Atacante externo, bot automatizado | R08, R17 |
| T10 | Ataques a bases de datos | Externa e interna | Inyección SQL en el sistema local de atenciones o consultas abusivas con una cuenta de privilegios excesivos. | ACT-05, ACT-07 | Ciberdelincuente | R04 |
| T11 | Interceptación en redes inalámbricas | Externa | Captura de tráfico o de credenciales desde la red de invitados o desde áreas cercanas a la sede. | ACT-01, ACT-21 | Actor oportunista | R09 |
| T12 | Cortes de energía, eventos naturales y fallas de equipos (adicional) | Ambiental | Lluvias intensas o cortes eléctricos que dejan sin enlace a una oficina territorial; equipos sin mantenimiento que fallan. | ACT-03, ACT-20, ACT-22, ACT-23 | No aplica (amenaza no intencional) | R12, R19 |

Cada amenaza de la guía tiene al menos un riesgo en la matriz, y cada riesgo de la matriz (R01 a R19) proviene de al menos una amenaza ⚪.

#### 3.2 Perfiles de posibles atacantes

Los perfiles se caracterizan por su motivación, capacidad y vectores, y se enlazan con los riesgos de la matriz y con las medidas de la sección 2.3 que los contienen ⚪.

| Perfil | Motivación | Capacidad | Vectores probables | Activos objetivo | Riesgos asociados | Medidas que lo contienen (2.3) | Relevancia para el caso ⚪ |
|---|---|---|---|---|---|---|---|
| Usuario interno negligente | Ninguna: error o desconocimiento. | Baja, con acceso legítimo. | Clic en phishing, envío erróneo, contraseñas débiles. | ACT-12, ACT-14, ACT-25 | R01, R07, R13, R15, R16 | M03, M05, M08 | Alta: 65 servidores públicos 🟢 (GPN, 2026c) con distinta formación en seguridad. |
| Usuario interno malintencionado | Venganza, beneficio económico o presión externa. | Media, con acceso legítimo. | Abuso de privilegios y filtración de expedientes u operativos. | ACT-14, ACT-15, ACT-16 | R03, R05, R18 | M04, M10 | Media: el acceso a datos de víctimas y de operativos lo vuelve atractivo. |
| Atacante externo | Notoriedad, protesta o curiosidad. | Media. | Desfiguración del portal y explotación de componentes expuestos. | ACT-09, ACT-22 | R08, R17 | M06, M09 | Media: el portal es visible y difunde información oficial. |
| Ciberdelincuente | Lucro: extorsión, fraude o venta de datos. | Media a alta. | Ransomware, phishing y venta de credenciales. | ACT-04, ACT-07, ACT-12 | R01, R02, R04, R06 | M03, M05, M06, M07 | Alta: una entidad con un solo puesto de TI 🟢 (GPN, 2026a) es un blanco atractivo. La institución identifica además a los grupos delictivos organizados como desafío de seguridad 🟢 (GPN, 2026c), y esos grupos podrían buscar información de operativos ⚪. |
| Bot automatizado | Explotación masiva de fallas conocidas. | Baja individualmente y alta en volumen. | Fuerza bruta, credenciales filtradas y exploits de gestores de contenidos. | ACT-09, ACT-12, ACT-25 | R01, R08, R17 | M03, M06 | Alta: ataca sin elegir objetivo. |
| Competidor desleal | Ventaja indebida en contrataciones o permisos. | Media. | Soborno, ingeniería social o alteración de expedientes. | ACT-08, ACT-16, ACT-19 | R14, R15 | M04, M10 | Baja a media: se traduce en oferentes de contratación pública (91 procesos en 2025 🟢; GPN, 2026c) o solicitantes de permisos. |
| Actor oportunista | Aprovechar una ocasión puntual. | Baja. | Robo de un portátil, equipo desbloqueado o Wi-Fi abierta. | ACT-02, ACT-21, ACT-24 | R09, R11, R16 | M01, M02, M09 | Media: las oficinas territoriales tienen un control físico más limitado. |

#### 3.3 Matriz de riesgos 5×5 y mapa de calor

**Método ⚪.** Para cada riesgo se estima la probabilidad (P) y el impacto (I) de 1 a 5; el nivel de riesgo es P × I. El método sigue el enfoque basado en activos de ISO/IEC 27005:2022 (ISO & IEC, 2022a).

| Valor | Probabilidad | Impacto |
|---|---|---|
| 1 | Rara: menos de una vez en 5 años. | Insignificante: sin efecto en servicios ni en datos personales. |
| 2 | Improbable: una vez en 2 a 5 años. | Menor: afectación interna de menos de un día, sin exposición de datos. |
| 3 | Posible: alrededor de una vez al año. | Moderado: interrupción de 1 a 3 días de un servicio o exposición de datos internos. |
| 4 | Probable: varias veces al año. | Mayor: interrupción de más de 3 días de servicios a la ciudadanía, exposición de datos personales o pérdida financiera relevante. |
| 5 | Casi cierta: mensual o con mayor frecuencia. | Catastrófico: exposición de datos de víctimas o de información de seguridad, riesgo para la integridad de las personas, sanciones legales o pérdida de confianza pública. |

**Niveles de riesgo:** Crítico, de 16 a 25; Alto, de 10 a 15; Moderado, de 5 a 9; Bajo, de 1 a 4.

**Opciones de tratamiento.** Se usan las cuatro de ISO/IEC 27005:2022: *mitigar* (aplicar controles para reducir el riesgo), *transferir* (compartirlo con un tercero, como un proveedor), *aceptar* (retenerlo de forma consciente) y *evitar* (eliminar la actividad que lo genera). En el caso se mitigan 17 riesgos, se transfiere uno (R17) y se acepta uno (R19). No se evita ninguno, porque las actividades expuestas son competencias legales de la Gobernación y no pueden abandonarse ⚪.

Las vulnerabilidades son supuestas para la réplica 🟣, salvo donde se indica otra etiqueta; el código G remite al registro de procedencia ([evidencias/05_registro_procedencia_datos.md](../evidencias/05_registro_procedencia_datos.md)). Las estimaciones de P e I son juicio del analista ⚪ y no datos oficiales. El código M de la medida remite a la sección 2.3. La columna *Origen* indica la procedencia de cada elemento del riesgo. Es la matriz única del proyecto: las entregas 2, 3 y 4 le añadirán los riesgos de sus bloques.

| ID | Activo afectado | Amenaza | Vulnerabilidad | P | I | Nivel | Clasificación | Tratamiento ⚪ | Plazo ⚪ | Origen |
|---|---|---|---|---|---|---|---|---|---|---|
| R01 | ACT-12 Directorio de cuentas; ACT-25 Correo | Robo de credenciales por phishing | Autenticación solo con contraseña y baja concienciación (G20). | 4 | 5 | 20 | Crítico | Mitigar (M03, M07, M08): MFA, concienciación antiphishing, filtrado de correo y alertas de inicios de sesión anómalos. | 0–30 días | Activos 🟣 (G10) y 🟢🟣 (G19); vulnerabilidad 🟣 (G20); P e I ⚪ |
| R02 | ACT-04 Servidor de directorio y archivos; ACT-07 BD | Ransomware | Antivirus sin EDR, parches atrasados y respaldos en la misma red (G22, G23). | 4 | 5 | 20 | Crítico | Mitigar (M05, M06, M09): copia fuera de línea, antimalware gestionado, parches y segmentación. | 0–30 días (fase 1) y 1–3 meses (fase 2) | Activos 🟣 (G04) y 🟢🟣 (G07); vulnerabilidad 🟣 (G22, G23); P e I ⚪ |
| R03 | ACT-14 Expedientes de medidas de protección | Acceso no autorizado o divulgación por un usuario interno | Permisos amplios y ausencia de registro de accesos (G24). | 3 | 5 | 15 | Alto | Mitigar (M04, M10): mínimo privilegio por rol, registro y revisión de accesos, cifrado y acuerdos de confidencialidad. | 1–3 meses | Activo 🟢 (GPN, 2026c); vulnerabilidad 🟣 (G24); P e I ⚪ |
| R04 | ACT-07 BD de atenciones; ACT-05 Servidor de aplicaciones | Ataque a la base de datos (inyección SQL) | Sistema local sin consultas parametrizadas ni validación de entradas (G25). | 3 | 5 | 15 | Alto | Mitigar (M04 y entregas 2 y 3): consultas parametrizadas, cuenta de base de datos con mínimo privilegio y pruebas de seguridad. | 1–3 meses | Activos 🟢🟣 (G07) y 🟣 (G05); vulnerabilidad 🟣 (G25); P e I ⚪ |
| R05 | ACT-15 Información de seguridad; ACT-24 Teléfonos móviles | Ingeniería social y fuga por mensajería no institucional | Coordinación de operativos por aplicaciones personales sin clasificar la información (G26). | 3 | 5 | 15 | Alto | Mitigar (M08): clasificación de la información, canal institucional cifrado, gestión de los móviles institucionales y capacitación. | 1–3 meses | Activos 🟢 (GPN, 2026c) y 🟣 (G18); vulnerabilidad 🟣 (G26); P e I ⚪ |
| R06 | ACT-25 Correo institucional | Suplantación de autoridades por correo | Sin SPF, DKIM ni DMARC y sin verificación de solicitudes (G21). | 4 | 4 | 16 | Crítico | Mitigar (M07, M08): SPF, DKIM y DMARC, verificación por un segundo canal y filtrado. | 0–30 días | Activo 🟢🟣 (GPN, 2026d; G19); vulnerabilidad 🟣 (G21); P e I ⚪ |
| R07 | ACT-06 NAS de respaldo; ACT-04 | Pérdida de información por falla de hardware o borrado | Respaldos sin pruebas de restauración ni copia externa (G23). | 3 | 4 | 12 | Alto | Mitigar (M05): pruebas periódicas de restauración y copia externa cifrada. | 1–3 meses | Activos 🟣 (G06, G04); vulnerabilidad 🟣 (G23); P e I ⚪ |
| R08 | ACT-09 Portal web institucional | Ataque al servicio web | Componentes del gestor de contenidos sin actualizar y sin firewall de aplicaciones web (G25). | 3 | 4 | 12 | Alto | Mitigar (M06): actualización, configuración segura, firewall de aplicaciones web y monitoreo de integridad. | 1–3 meses | Activo 🟢🟣 (GPN, s. f.-a; G09); vulnerabilidad 🟣 (G25); P e I ⚪ |
| R09 | ACT-21 Red inalámbrica | Interceptación en redes inalámbricas | WPA2 con clave compartida y red de invitados sin aislamiento (G15). | 3 | 4 | 12 | Alto | Mitigar (M09): WPA3-Enterprise o 802.1X y red de invitados en una VLAN aislada. | 3–6 meses | Activo 🟣 (G15); vulnerabilidad 🟣 (G15); P e I ⚪ |
| R10 | ACT-20 Red LAN de la sede | Accesos no autorizados y movimiento lateral | Red plana sin segmentación ni listas de control de acceso (G14). | 3 | 4 | 12 | Alto | Mitigar (M09): VLAN por función, listas de control de acceso y firewall interno. | 3–6 meses | Activo 🟣 (G14); vulnerabilidad 🟣 (G14); P e I ⚪ |
| R11 | ACT-01 y ACT-02 Estaciones de trabajo | Malware por descargas o medios extraíbles | Usuarios con privilegios de administrador local (G22). | 4 | 3 | 12 | Alto | Mitigar (M04, M06): retirar los privilegios locales, antimalware gestionado y bloqueo de la ejecución automática de USB. | 1–3 meses | Activos 🟣 (G01) y 🟢🟣 (G02); vulnerabilidad 🟣 (G22); P e I ⚪ |
| R12 | ACT-23 Conectividad territorial | Interrupción por corte eléctrico o caída del enlace | Enlace único sin respaldo ni UPS (G17). | 4 | 3 | 12 | Alto | Mitigar (M02): UPS, enlace móvil secundario y procedimiento de atención manual. | 3–6 meses | Activo 🟢🟣 (GPN, 2026a; G17); vulnerabilidad 🟣 (G17); P e I ⚪ |
| R13 | ACT-04 y ACT-12, administrados por TI | Error humano y pérdida de conocimiento técnico | Un único puesto de analista de TI 🟢 (GPN, 2026a) y documentación técnica insuficiente 🟣 (G27). | 3 | 4 | 12 | Alto | Mitigar: documentar procedimientos, custodiar cuentas de emergencia y acordar soporte con el Ministerio de Gobierno o un proveedor. | 3–6 meses | Activos 🟣 (G04, G10); vulnerabilidad 🟢 y 🟣 (G27); P e I ⚪ |
| R14 | ACT-13 Certificados de firma electrónica | Uso indebido de un certificado | Dispositivos de firma con custodia compartida (G11). | 2 | 5 | 10 | Alto | Mitigar: custodia personal, PIN robusto y revocación inmediata ante pérdida (ISO 5.17, 8.24). | 0–30 días | Activo 🟢🟣 (GPN, s. f.-a; G11); vulnerabilidad 🟣 (G11); P e I ⚪ |
| R15 | ACT-16 Información financiera; ACT-10 SITMINT | Error humano en los registros de recaudación | Falta de doble control y de conciliación periódica (G27). | 3 | 3 | 9 | Moderado | Mitigar (M04): segregación de funciones y conciliaciones mensuales. | 3–6 meses | Activos 🟢 (GPN, 2026c; 2026d); vulnerabilidad 🟣 (G27); P e I ⚪ |
| R16 | ACT-03 Impresoras; ACT-19 Documentación | Exposición de documentos impresos | Sin política de escritorio limpio ni impresión segura (G27). | 3 | 2 | 6 | Moderado | Mitigar (M02): escritorio limpio e impresión con liberación por PIN. | 3–6 meses | Activos 🟣 (G03) y 🟢🟣 (G13); vulnerabilidad 🟣 (G27); P e I ⚪ |
| R17 | ACT-09 Portal web institucional | Indisponibilidad por tráfico automatizado o denegación de servicio | Alojamiento sin protección contra denegación de servicio ni límites de tasa (G25). | 2 | 3 | 6 | Moderado | Transferir: protección del proveedor de alojamiento o red de distribución de contenidos, y límites de tasa. | 3–6 meses | Activo 🟢🟣 (GPN, s. f.-a; G09); vulnerabilidad 🟣 (G25); P e I ⚪ |
| R18 | ACT-18 Expedientes del personal | Acceso no autorizado a datos del personal | Carpetas compartidas sin control por rol (G24). | 2 | 3 | 6 | Moderado | Mitigar (M04, M10): control de acceso por rol y registro de accesos. | 1–3 meses | Activo 🟢🟣 (GPN, 2026c; G12); vulnerabilidad 🟣 (G24); P e I ⚪ |
| R19 | ACT-03 Impresoras y escáneres | Falla del equipo | Equipos sin contrato de mantenimiento (G27). | 2 | 1 | 2 | Bajo | Aceptar: mantenimiento preventivo y reposición cuando falle. | Revisión anual | Activo 🟣 (G03); vulnerabilidad 🟣 (G27); P e I ⚪ |

**Justificación de las estimaciones de los 19 riesgos ⚪.** Las estimaciones combinan el panorama de amenazas (ENISA, 2024; Verizon, 2025) con los datos públicos del caso. No se basan en estadísticas de incidentes de la institución, que no son públicas.

| Riesgo | P | Por qué esa probabilidad ⚪ | I | Por qué ese impacto ⚪ |
|---|---|---|---|---|
| R01 | 4 | El phishing llega a cualquier buzón varias veces al año y la réplica solo pide contraseña. | 5 | Una cuenta comprometida da acceso al correo, a los archivos y a la suplantación de autoridades. |
| R02 | 4 | El ransomware es una de las amenazas más frecuentes del panorama europeo, y la réplica no tiene EDR ni parches al día. | 5 | Los respaldos están en la misma red: un cifrado exitoso puede dejar a la sede sin datos ni forma de recuperarlos. |
| R03 | 3 | Exige un usuario con intención o descuido, pero los permisos amplios no lo impiden. | 5 | Expone a personas protegidas (166 medidas en 2025 🟢; GPN, 2026c) y supone incumplir la LOPDP. |
| R04 | 3 | La falla de código es supuesta y requiere un atacante que la encuentre. | 5 | Permite extraer o alterar en bloque datos de atenciones y de medidas de protección. |
| R05 | 3 | La mensajería personal es una práctica extendida, pero la fuga requiere un engaño o un reenvío concreto. | 5 | La filtración de un operativo puede poner en riesgo al personal y a la ciudadanía. |
| R06 | 4 | Sin DMARC, cualquiera puede enviar correo con el dominio institucional sin esfuerzo técnico. | 4 | Fraude y desinformación con daño reputacional, aunque sin exposición directa de datos de víctimas. |
| R07 | 3 | Las fallas de disco y los borrados ocurren con cierta regularidad y los respaldos no se han probado. | 4 | Se perderían expedientes y documentos sin copia externa que permita recuperarlos todos. |
| R08 | 3 | El portal es público y sus componentes sin actualizar se exploran con herramientas automatizadas. | 4 | La alteración del portal afecta la transparencia y la imagen institucional, y obliga a restaurarlo. |
| R09 | 3 | Requiere que el atacante esté dentro del alcance de la señal y conozca o capture la clave compartida. | 4 | Da acceso a la red interna y al tráfico de los usuarios de la sede. |
| R10 | 3 | Necesita un primer equipo comprometido; desde ahí la red plana no pone barreras. | 4 | Un incidente local se extiende a los servidores y a varias unidades. |
| R11 | 4 | Las descargas y las memorias USB son de uso diario y los usuarios pueden instalar programas. | 3 | Afecta a equipos concretos, que se pueden reinstalar, con interrupción del trabajo del área. |
| R12 | 4 | Los cortes de energía o de enlace son esperables en oficinas territoriales con un solo proveedor. | 3 | Suspende la atención en línea de la oficina afectada hasta recuperar el servicio; no expone datos. |
| R13 | 3 | El conocimiento depende de una sola persona, por lo que una ausencia o un cambio de personal es posible. | 4 | Retrasa la recuperación de servidores y cuentas, y puede prolongar una interrupción. |
| R14 | 2 | Exige acceder al dispositivo o a la clave de firma de otra persona. | 5 | Un documento firmado en nombre de una autoridad tiene efectos legales. |
| R15 | 3 | El registro manual sin doble control permite errores periódicos. | 3 | Genera diferencias en la recaudación que se pueden corregir al conciliar. |
| R16 | 3 | La impresión de oficios es habitual y no hay retiro controlado. | 2 | Afecta a documentos sueltos y a un número reducido de personas. |
| R17 | 2 | La institución no es un objetivo frecuente de este tipo de ataque. | 3 | Deja el portal fuera de servicio temporalmente, sin pérdida de datos. |
| R18 | 2 | Requiere un usuario interno que busque o abra carpetas que no le corresponden. | 3 | Expone datos personales de un grupo acotado, el personal de la institución. |
| R19 | 2 | Las fallas de impresoras y escáneres son ocasionales. | 1 | Hay otros equipos y la tarea se puede posponer. |

**Mapa de calor 5×5 ⚪.** Cada celda muestra el nivel (P × I), su clasificación (C crítico, A alto, M moderado, B bajo) y los identificadores de los riesgos ubicados en ella. Las filas son el impacto y las columnas la probabilidad.

| Impacto \ Probabilidad | 1 Rara | 2 Improbable | 3 Posible | 4 Probable | 5 Casi cierta |
|---|---|---|---|---|---|
| 5 Catastrófico | 5 M | 10 A: R14 | 15 A: R03, R04, R05 | 20 C: R01, R02 | 25 C |
| 4 Mayor | 4 B | 8 M | 12 A: R07, R08, R09, R10, R13 | 16 C: R06 | 20 C |
| 3 Moderado | 3 B | 6 M: R17, R18 | 9 M: R15 | 12 A: R11, R12 | 15 A |
| 2 Menor | 2 B | 4 B | 6 M: R16 | 8 M | 10 A |
| 1 Insignificante | 1 B | 2 B: R19 | 3 B | 4 B | 5 M |

**Resultado.** La matriz tiene 19 riesgos: 3 críticos (R01, R02 y R06), 11 altos, 4 moderados y 1 bajo. R03, R04 y R05 quedan en nivel 15, el límite superior de la banda alta; por su impacto catastrófico sobre personas se priorizan casi como críticos en la sección 3.4. Los riesgos de mayor nivel se concentran en los activos de mayor criticidad CID (1.4): ACT-04, ACT-07, ACT-12 y ACT-14.

Evidencia: [evidencias/A3.3-matriz-riesgos.xlsx](../evidencias/A3.3-matriz-riesgos.xlsx), con las hojas *Matriz*, *Mapa de calor*, *Escalas*, *Priorización*, *Hoja de ruta* y *Plan de tratamiento*.

#### 3.4 Priorización de los riesgos

**Criterios ⚪.** La prioridad no depende solo del nivel. Se combinan tres criterios y un orden de decisión:

| Criterio | Qué mide | Escala usada ⚪ |
|---|---|---|
| Nivel de riesgo | P × I de la matriz (3.3). | Crítico, Alto, Moderado o Bajo. |
| Impacto en la operación | Qué parte de la institución se detiene o a quién se daña si el riesgo se materializa. | *Muy alto:* daña a personas o paraliza la sede. *Alto:* interrumpe servicios a la ciudadanía o destruye datos. *Medio:* afecta procesos internos. *Bajo:* molestia menor. |
| Costo y esfuerzo | Lo que cuesta tratarlo con un solo puesto de TI; escala de la sección 2.3. | Costo y esfuerzo Bajo, Medio o Alto. |

**Reglas de decisión ⚪:**

1. Todo riesgo crítico se trata en los primeros 30 días, al menos en una primera fase.
2. Un riesgo de costo y esfuerzo bajos con nivel Alto se trata también en 0–30 días: es una ganancia rápida.
3. Un riesgo con impacto muy alto sobre personas se trata en 1–3 meses como máximo, aunque su nivel sea solo Alto.
4. Los demás riesgos altos se tratan en 1–3 o en 3–6 meses según su esfuerzo y su dependencia de otras medidas.
5. Los moderados se tratan junto con medidas ya previstas o en 3–6 meses; los bajos se aceptan y se revisan cada año.

La tabla ordena los 19 riesgos según esas reglas.

| Orden | Riesgo | Nivel | Impacto en la operación ⚪ | Costo / esfuerzo ⚪ | Horizonte ⚪ | Justificación ⚪ |
|---|---|---|---|---|---|---|
| 1 | R01 | 20 Crítico | Muy alto: abre el acceso al correo y a los archivos de toda la sede. | Bajo / Bajo | 0–30 días | Nivel máximo y control barato: MFA y filtrado no requieren compras y cortan la ruta hacia R02. |
| 2 | R02 | 20 Crítico | Muy alto: puede paralizar la sede y dejarla sin datos. | Medio / Medio | 0–30 días (fase 1) y 1–3 meses (fase 2) | Nivel máximo. La copia fuera de línea (fase 1) es barata y asegura la recuperación aunque el ataque ocurra. |
| 3 | R06 | 16 Crítico | Alto: fraude y desinformación con el dominio institucional. | Bajo / Bajo | 0–30 días | Crítico y el más barato de tratar: registros DNS y un procedimiento escrito. |
| 4 | R14 | 10 Alto | Muy alto si ocurre: documentos oficiales firmados sin autorización. | Bajo / Bajo | 0–30 días | Nivel en el límite inferior de Alto, pero la custodia personal casi no cuesta: ganancia rápida (regla 2). |
| 5 | R03 | 15 Alto | Muy alto: pone en riesgo a las personas protegidas. | Bajo / Medio | 1–3 meses | A un punto del crítico y con impacto catastrófico (regla 3); antes de aplicar permisos hay que definir los roles por carpeta. |
| 6 | R04 | 15 Alto | Muy alto: extracción masiva de datos personales. | Bajo / Medio | 1–3 meses | Depende de corregir el código del sistema local; se trabaja con las entregas 2 y 3 (regla 3). |
| 7 | R05 | 15 Alto | Muy alto: puede comprometer operativos y al personal. | Bajo / Medio | 1–3 meses | Es un cambio de práctica: necesita un canal institucional y capacitación antes de exigir su uso (regla 3). |
| 8 | R08 | 12 Alto | Alto: desinformación y daño reputacional del portal. | Bajo / Medio | 1–3 meses | Los parches mensuales del gestor de contenidos eliminan las fallas conocidas con poco esfuerzo. |
| 9 | R11 | 12 Alto | Medio: afecta estaciones y puede propagarse. | Bajo / Medio | 1–3 meses | Retirar los privilegios locales es barato y reduce también R02. |
| 10 | R07 | 12 Alto | Alto: pérdida definitiva de expedientes. | Medio / Medio | 1–3 meses | Se hace junto con la fase 2 de R02: las pruebas de restauración sirven a ambos. |
| 11 | R18 | 6 Moderado | Medio: expedientes del personal. | Bajo / Medio | 1–3 meses | Usa los mismos permisos y registros que R03, sin costo adicional (regla 5). |
| 12 | R09 | 12 Alto | Medio: captura de credenciales y acceso a la red interna. | Bajo / Medio | 3–6 meses | Exige configurar VLAN y reconfigurar puntos de acceso en una ventana de mantenimiento. |
| 13 | R10 | 12 Alto | Alto: propagación del malware hasta los servidores. | Bajo / Medio | 3–6 meses | Misma segmentación que R09; mientras tanto R02 ya cuenta con una copia aislada. |
| 14 | R12 | 12 Alto | Alto: suspensión de la atención en cantones y parroquias. | Medio / Medio | 3–6 meses | Requiere comprar UPS y contratar un enlace; el procedimiento manual cubre la atención mientras tanto. |
| 15 | R13 | 12 Alto | Alto: dependencia de una sola persona. | Bajo / Medio | 3–6 meses | Documentar y acordar soporte externo lleva tiempo y no es más urgente que los anteriores. |
| 16 | R15 | 9 Moderado | Medio: errores en la recaudación. | Bajo / Medio | 3–6 meses | Se vigila con una conciliación mensual. |
| 17 | R16 | 6 Moderado | Bajo: exposición de papeles. | Bajo / Bajo | 3–6 meses | Se resuelve con escritorio limpio e impresión por PIN. |
| 18 | R17 | 6 Moderado | Medio: portal fuera de servicio por horas. | Bajo / Bajo | 3–6 meses | Se transfiere la protección al proveedor del alojamiento. |
| 19 | R19 | 2 Bajo | Bajo: impresoras sin servicio. | Bajo / Bajo | Revisión anual | Se acepta; el impacto es insignificante. |

**Hoja de ruta ⚪.** Las acciones se agrupan por horizonte. Los responsables son roles, no personas, y los indicadores son propuestas del analista.

| Horizonte | Acciones (medidas de 2.3) | Riesgos | Responsable (rol) ⚪ | Costo / esfuerzo ⚪ | Indicador de cumplimiento ⚪ |
|---|---|---|---|---|---|
| 0–30 días | Activar MFA por aplicación móvil en correo, acceso remoto y cuentas administrativas (M03). | R01 | Unidad de TI | Bajo / Bajo | 100 % de las cuentas con MFA. |
| 0–30 días | Publicar SPF, DKIM y DMARC (en modo de monitoreo) y fijar el procedimiento de verificación por un segundo canal (M07). | R06, R01 | Unidad de TI y máxima autoridad | Bajo / Bajo | Registros DNS publicados y procedimiento aprobado. |
| 0–30 días | Copia fuera de línea de los expedientes y del servidor de archivos, y parches críticos del servidor (M05 y M06, fase 1). | R02 | Unidad de TI | Medio / Bajo | Copia verificada y guardada fuera de la red. |
| 0–30 días | Custodia personal de los dispositivos de firma y procedimiento de revocación. | R14 | Titulares de certificados y Unidad de TI | Bajo / Bajo | Un dispositivo por titular, inventariado. |
| 0–30 días | Inventario de cuentas y baja de las inactivas (preparación de M04). | R03, R18 | Unidad de TI y Talento Humano | Bajo / Bajo | Lista de cuentas depurada. |
| 1–3 meses | Mínimo privilegio por rol en las carpetas de expedientes y de personal, y registro de accesos (M04 y M10, fase 1). | R03, R18 | Unidad de TI y dueños de cada proceso | Bajo / Medio | Permisos revisados y registro de accesos activo. |
| 1–3 meses | Consultas parametrizadas, validación de entradas y cuenta de base de datos con mínimo privilegio en el sistema local de atenciones (entregas 2 y 3). | R04 | Unidad de TI y responsable del sistema | Bajo / Medio | Pruebas de seguridad superadas en la réplica. |
| 1–3 meses | Clasificación de la información, canal institucional cifrado para operativos y capacitación anual (M08). | R05 | Responsable de seguridad y Talento Humano | Bajo / Medio | Canal en uso y porcentaje del personal capacitado. |
| 1–3 meses | Antimalware gestionado, parches mensuales y retiro de privilegios de administrador local (M06 y M04). | R02 (fase 2), R08, R11 | Unidad de TI | Bajo / Medio | Parches al día y sin administradores locales injustificados. |
| 1–3 meses | Pruebas de restauración y copia externa cifrada (M05, fase 2). | R02, R07 | Unidad de TI | Medio / Medio | Una restauración exitosa y documentada por trimestre. |
| 3–6 meses | VLAN por función, Wi-Fi de invitados aislada y WPA3 o 802.1X (M09). | R09, R10 | Unidad de TI | Bajo / Medio | Redes segmentadas; los invitados no alcanzan la red interna. |
| 3–6 meses | UPS, enlace móvil de respaldo y procedimiento manual de atención (M02). | R12 | Unidad de TI y oficinas territoriales | Medio / Medio | Una oficina territorial opera durante un corte simulado. |
| 3–6 meses | Procedimientos técnicos documentados, cuentas de emergencia custodiadas y soporte externo acordado. | R13 | Unidad de TI y Ministerio de Gobierno | Bajo / Medio | Procedimientos clave documentados y soporte acordado. |
| 3–6 meses | Doble control y conciliación mensual de la recaudación; escritorio limpio e impresión por PIN (M04 y M02). | R15, R16 | Unidad financiera y Talento Humano | Bajo / Medio | Conciliación mensual firmada. |
| 3–6 meses | Protección contra denegación de servicio del proveedor de alojamiento y límites de tasa (transferir). | R17 | Unidad de TI y proveedor | Bajo / Bajo | Acuerdo de servicio con protección documentada. |
| 3–6 meses | Registro centralizado con una herramienta libre y relojes sincronizados (M10, fase 2). | R03, R18 | Unidad de TI | Bajo / Alto | Alertas sobre accesos anómalos a expedientes. |
| Permanente | Mantenimiento preventivo y revisión anual de lo aceptado. | R19 | Unidad de TI | Bajo / Bajo | Revisión anual registrada. |

**Tipos de control ⚪.** La guía pide distinguir cuáles riesgos se gestionan con controles preventivos, correctivos o de monitoreo. Los preventivos (reducen la probabilidad) dominan: R01, R03 a R06, R08 a R11 y R14. Los correctivos (reducen el impacto o el tiempo de recuperación) son R02, R07, R12 y R13. Los de monitoreo detectan el evento a tiempo: R15, R16 y R18. R17 se transfiere al proveedor y R19 se acepta.

**Plan de tratamiento y riesgo residual ⚪.** Para cada riesgo se indica el horizonte, el tipo de control, las medidas de 2.3 y una *estimación* del riesgo residual una vez aplicadas. El residual es una proyección del analista para comparar opciones, no una medición.

| Riesgo | Nivel inicial | Horizonte | Tipo de control | Medidas (2.3) | P residual ⚪ | I residual ⚪ | Nivel residual ⚪ | Clasificación residual |
|---|---|---|---|---|---|---|---|---|
| R01 | 20 | 0–30 días | Preventivo y de monitoreo | M03, M07, M08, M10 | 2 | 4 | 8 | Moderado |
| R02 | 20 | 0–30 días (fase 1) y 1–3 meses (fase 2) | Preventivo y correctivo | M05, M06, M09 | 3 | 3 | 9 | Moderado |
| R03 | 15 | 1–3 meses | Preventivo y de monitoreo | M04, M10 | 2 | 5 | 10 | Alto |
| R04 | 15 | 1–3 meses | Preventivo | M04; entregas 2 y 3 | 2 | 5 | 10 | Alto |
| R05 | 15 | 1–3 meses | Preventivo | M08 | 2 | 5 | 10 | Alto |
| R06 | 16 | 0–30 días | Preventivo | M07, M08 | 2 | 4 | 8 | Moderado |
| R07 | 12 | 1–3 meses | Correctivo | M05 | 3 | 2 | 6 | Moderado |
| R08 | 12 | 1–3 meses | Preventivo | M06 | 2 | 4 | 8 | Moderado |
| R09 | 12 | 3–6 meses | Preventivo | M09 | 2 | 3 | 6 | Moderado |
| R10 | 12 | 3–6 meses | Preventivo | M09 | 2 | 3 | 6 | Moderado |
| R11 | 12 | 1–3 meses | Preventivo | M04, M06 | 2 | 3 | 6 | Moderado |
| R12 | 12 | 3–6 meses | Correctivo | M02 | 4 | 2 | 8 | Moderado |
| R13 | 12 | 3–6 meses | Correctivo | Documentación y soporte externo | 2 | 4 | 8 | Moderado |
| R14 | 10 | 0–30 días | Preventivo | Custodia personal del certificado | 1 | 5 | 5 | Moderado |
| R15 | 9 | 3–6 meses | De monitoreo | M04 | 2 | 2 | 4 | Bajo |
| R16 | 6 | 3–6 meses | Preventivo y de monitoreo | M02 | 2 | 2 | 4 | Bajo |
| R17 | 6 | 3–6 meses | Transferido al proveedor | Protección del alojamiento | 1 | 3 | 3 | Bajo |
| R18 | 6 | 1–3 meses | De monitoreo | M04, M10 | 1 | 3 | 3 | Bajo |
| R19 | 2 | Revisión anual | Ninguno adicional | Mantenimiento preventivo | 2 | 1 | 2 | Bajo |

Con el plan aplicado no quedaría ningún riesgo crítico: 3 altos, 11 moderados y 5 bajos ⚪. Los tres altos residuales (R03, R04 y R05) conservan impacto catastrófico porque afectan a personas, y los controles reducen la probabilidad pero no la gravedad. Por eso deben quedar bajo monitoreo continuo y su riesgo residual debe aceptarlo formalmente la máxima autoridad, como exige el tratamiento de riesgos de ISO/IEC 27001:2022, cláusula 6.1.3.

**Por qué este orden ⚪:**

- **R01 y R02 tienen el nivel más alto (20).** Un phishing exitoso entrega las credenciales que abren el camino al ransomware, y ambos pueden paralizar a toda la institución.
- **R06 es el riesgo crítico más barato de tratar.** Configurar SPF, DKIM y DMARC y un procedimiento de verificación por un segundo canal no requiere inversión en infraestructura.
- **R03, R04 y R05 afectan a personas, no solo a datos.** Su nivel es Alto (15), pero la exposición de un expediente de protección o de un operativo puede poner en riesgo a víctimas, a servidores públicos o a la ciudadanía; por eso entran en el primer tramo de 1–3 meses.
- **R04 depende del sistema local de atenciones.** Su tratamiento se validará en la entrega 2 (seguridad web) y en la entrega 3 (bases de datos).
- **R14 se adelanta por su bajo costo.** Es un riesgo de nivel 10 que se resuelve con un cambio de custodia.

La sección 2.5 explica por qué se eligió cada control de los seis riesgos de mayor prioridad frente a sus alternativas.

## Conclusiones parciales

1. **Entorno y activos.** Se caracterizó la Gobernación de Napo y se inventariaron 25 activos que cubren las nueve categorías de la guía. De ellos, 4 son de criticidad CID máxima (el servidor de directorio y archivos, la base de datos de atenciones y medidas de protección, el directorio de cuentas y los expedientes de medidas de protección), y 15 más son de nivel Alto. Los datos se distribuyen en 6 públicos, 9 mixtos y 10 generados, de modo que cada afirmación puede rastrearse hasta su procedencia.
2. **Fundamentos y estándares.** Los ocho conceptos básicos se aplicaron con ejemplos concretos y el caso se relacionó con las cláusulas de ISO/IEC 27001:2022, los controles de ISO/IEC 27002:2022, las subcategorías de NIST CSF 2.0 y las salvaguardas de CIS Controls v8. Se definieron diez medidas de seguridad física y lógica, ocho de ellas de costo bajo, adecuadas al presupuesto público de la institución y a su único puesto de TI.
3. **Riesgos.** La matriz de 5×5 contiene 19 riesgos: 3 críticos (robo de credenciales por phishing, ransomware y suplantación de autoridades por correo), 11 altos, 4 moderados y 1 bajo. Los riesgos de mayor nivel se concentran en los activos de mayor criticidad CID y tienen controles de costo bajo, como la autenticación multifactor, la autenticación del dominio de correo y los permisos por rol.
4. **Priorización.** Con el nivel, el impacto en la operación y el costo y esfuerzo como criterios, tres riesgos de nivel alto (R03, R04 y R05) se tratan en 1 a 3 meses por su impacto catastrófico sobre las personas protegidas. La hoja de ruta ubica 4 riesgos en 0 a 30 días, 8 en 1 a 3 meses y 7 en 3 a 6 meses, y acepta uno con revisión anual; R02 figura en los dos primeros horizontes porque se trata en dos fases.
5. **Riesgo residual.** Con el plan aplicado no quedaría ningún riesgo crítico. Los tres altos que persisten conservan impacto catastrófico, por lo que deben mantenerse bajo monitoreo y aceptarse formalmente por la máxima autoridad.
6. **Alcance y límites.** Toda la infraestructura técnica, las vulnerabilidades y las estimaciones de probabilidad e impacto son supuestas o son juicio del analista; no constituyen hallazgos sobre los sistemas reales de la Gobernación. La matriz de riesgos queda lista para ampliarse con las entregas 2, 3 y 4.

### Limitaciones del trabajo

Estos puntos no se pueden resolver con la información pública disponible; se declaran para delimitar el alcance.

1. **Plataformas reales.** La plataforma de correo, la gestión documental y el registro de atenciones no son públicos; en la réplica son elementos generados 🟣.
2. **Medidas de protección.** El informe no detalla si las 166 medidas administrativas de protección corresponden en su totalidad a la protección de mujeres víctimas de violencia.
3. **Monto ejecutado en 2025.** Difiere entre el informe narrativo (USD 1.084.669,44) y la ficha LOTAIP del literal g (USD 1.088.769,43). Por eso se usa el presupuesto asignado (USD 1.089.142,17), que coincide en ambas fuentes (GPN, 2026c; GPN, 2026d).

## Bibliografía

Todas las referencias fechadas son de 2021 a 2026. Las referencias sin fecha (s. f.) son páginas institucionales o documentos sin año de publicación visible.

Center for Internet Security. (2021). *CIS Critical Security Controls version 8*. https://www.cisecurity.org/controls/v8

Center for Internet Security. (s. f.). *CIS Controls v8 implementation groups* [Folleto]. Recuperado el 19 de diciembre de 2026, de https://security.vt.edu/docs/policies/CIS_Controls_v8_Implementation_Groups_Handout.22.02.pdf

European Union Agency for Cybersecurity. (2024). *ENISA threat landscape 2024*. https://www.enisa.europa.eu/publications/enisa-threat-landscape-2024

Gobernación de la Provincia de Napo. (2026a). *Distributivo de personal: junio 2026* [LOTAIP, literal b2]. https://www.gobernacionnapo.gob.ec/new/wp-content/uploads/2026/06/b2-Distributivo-de-personal-5.pdf

Gobernación de la Provincia de Napo. (2026b). *Formulario de rendición de cuentas 2025*. https://www.gobernacionnapo.gob.ec/new/wp-content/uploads/2026/04/FORMULARIO-RENDICION-DE-CUENTAS-GDN.pdf

Gobernación de la Provincia de Napo. (2026c). *Informe narrativo de rendición de cuentas 2025* [Versión preliminar]. https://www.gobernacionnapo.gob.ec/new/wp-content/uploads/2026/04/INFORME-NARRATIVO-signed-1.pdf

Gobernación de la Provincia de Napo. (2026d). *Presupuesto de la institución: julio 2026* [LOTAIP, literal g]. https://www.gobernacionnapo.gob.ec/new/wp-content/uploads/2026/08/g-Presupuesto-de-la-institucion.pdf

Gobernación de la Provincia de Napo. (s. f.-a). *Gobernación de Napo* [Portal institucional]. Recuperado el 18 de diciembre de 2026, de https://www.gobernacionnapo.gob.ec/new/

Gobernación de la Provincia de Napo. (s. f.-b). *Objetivos*. Recuperado el 18 de diciembre de 2026, de https://www.gobernacionnapo.gob.ec/new/objetivos/

Gobernación de la Provincia de Napo. (s. f.-c). *Organigrama* [Imagen]. Recuperado el 18 de diciembre de 2026, de https://www.gobernacionnapo.gob.ec/new/organigrama/

Gobernación de la Provincia de Napo. (s. f.-d). *Valores / Misión / Visión*. Recuperado el 18 de diciembre de 2026, de https://www.gobernacionnapo.gob.ec/new/valores/

International Organization for Standardization & International Electrotechnical Commission. (2022a). *Information security, cybersecurity and privacy protection — Guidance on managing information security risks* (ISO/IEC 27005:2022). https://www.iso.org/standard/80585.html

International Organization for Standardization & International Electrotechnical Commission. (2022b). *Information security, cybersecurity and privacy protection — Information security controls* (ISO/IEC 27002:2022). https://www.iso.org/standard/75652.html

International Organization for Standardization & International Electrotechnical Commission. (2022c). *Information security, cybersecurity and privacy protection — Information security management systems — Requirements* (ISO/IEC 27001:2022). https://www.iso.org/standard/27001

Ley Orgánica de Protección de Datos Personales. (2021). Registro Oficial Quinto Suplemento No. 459, 26 de mayo de 2021. https://www.gob.ec/regulaciones/ley-organica-proteccion-datos-personales

Ministerio de Gobierno. (2024). *Acuerdo Ministerial Nro. 155* [Reforma al estatuto orgánico del Ministerio de Gobierno]. https://www.gobernacionnapo.gob.ec/new/wp-content/uploads/2024/06/ministerial_155_aprobaciOn_de_reforma_del_estatuto_orgAnico_21_03_24-signed0686655001711662849.pdf

Ministerio de Telecomunicaciones y de la Sociedad de la Información. (2024). *Acuerdo Nro. MINTEL-MINTEL-2024-0003* [Expedición del Esquema Gubernamental de Seguridad de la Información, EGSI]. Registro Oficial Tercer Suplemento No. 509, 1 de marzo de 2024. https://www.gobiernoelectronico.gob.ec/wp-content/uploads/2024/03/Registro-Oficial-Acuerdo-Ministerial-No.-0003-2024-EGSI-version-3.0.pdf

Ministerio de Telecomunicaciones y de la Sociedad de la Información. (2026). *Acuerdo Nro. MINTEL-MINTEL-2026-0008* [Reforma al Acuerdo MINTEL-MINTEL-2024-0003, EGSI]. Registro Oficial Séptimo Suplemento No. 399, 28 de octubre de 2026. https://www.gobiernoelectronico.gob.ec/wp-content/uploads/2026/11/Reforma-Acuerdo-No.-MINTEL-MINTEL-2024-0003-EGSI-v3_Micrositio.pdf

National Institute of Standards and Technology. (2024). *The NIST Cybersecurity Framework (CSF) 2.0* (NIST CSWP 29). https://doi.org/10.6028/NIST.CSWP.29

National Institute of Standards and Technology. (s. f.). *Glossary*. Computer Security Resource Center. Recuperado el 18 de diciembre de 2026, de https://csrc.nist.gov/glossary

Universidad Estatal Amazónica. (s. f.). *Guía de prácticas #01: Diseño, análisis y evaluación de un esquema integral de seguridad informática para sistemas web, bases de datos y redes LAN e inalámbricas en un entorno organizacional controlado* (Asignatura Seguridad Informática, UEA-L-UFPTI-015) [Documento institucional].

Verizon. (2025). *2025 Data breach investigations report*. https://www.verizon.com/business/resources/reports/2025-dbir-data-breach-investigations-report.pdf

## Anexos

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
