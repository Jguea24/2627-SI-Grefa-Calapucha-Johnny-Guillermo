# Graph Report - 2627-SI-Grefa-Calapucha-Johnny-Guillermo  (2026-12-19)

## Corpus Check
- 16 files · ~66,635 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 15, .drawio 2, .pptx 1)

## Summary
- 381 nodes · 882 edges · 21 communities (20 shown, 1 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 23 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7cf699aa`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Entrega 3: Seguridad en bases de datos
- Actividad 6: Seguridad en redes LAN e inalámbricas
- Actividad 8: Propuesta integral de seguridad informática
- Diez medidas de seguridad física y lógica del caso (M01 a M10)
- Diagrama general del entorno tecnológico
- Desarrollo de las secciones 1 a 3 (Entrega 01)
- Entorno, activos y conectividad
- Estructura común de cada entrega
- Amenazas y ataques
- Tráfico, monitoreo y logs
- Perfiles de atacantes
- generar_evidencias.py
- exportar_informe_word.py
- generar_presentacion.js
- Controles de desarrollo seguro
- Entrega 2: Seguridad web
- Guía de Prácticas #01 de Seguridad Informática
- Repositorio del proyecto de la Guía #01
- Entrega 4: Redes LAN/Wi-Fi y propuesta final
- OWASP (buenas prácticas de seguridad web)

## God Nodes (most connected - your core abstractions)
1. `Desarrollo de las secciones 1 a 3 (Entrega 01)` - 43 edges
2. `Matriz de riesgos A3.3 del caso (19 riesgos)` - 37 edges
3. `Entrega 1: Fundamentos y riesgos` - 35 edges
4. `Entrega 4: Redes LAN/Wi-Fi y propuesta final` - 27 edges
5. `Actividad 8: Propuesta integral de seguridad informática` - 21 edges
6. `Informe de avance 01 en formato UEA (INFORME_AVANCE_01.md)` - 21 edges
7. `Inventario de 25 activos de información del caso (ACT-01 a ACT-25)` - 20 edges
8. `Diez medidas de seguridad física y lógica del caso (M01 a M10)` - 20 edges
9. `Diagrama A1.5 del entorno tecnológico (PNG)` - 19 edges
10. `Entrega 2: Seguridad web` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Autenticación multifactor (MFA)` --conceptually_related_to--> `Control de autenticación`  [INFERRED]
  entregas/entrega-01-fundamentos-y-riesgos/documento/desarrollo-secciones-1-3.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf
- `R12 Interrupción de la conectividad territorial` --references--> `Continuidad de servicios`  [INFERRED]
  entregas/entrega-01-fundamentos-y-riesgos/documento/desarrollo-secciones-1-3.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf
- `R11 Malware por descargas o medios extraíbles` --references--> `Malware`  [EXTRACTED]
  entregas/entrega-01-fundamentos-y-riesgos/documento/desarrollo-secciones-1-3.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf
- `R06 Suplantación de autoridades por correo` --references--> `Ingeniería social`  [INFERRED]
  entregas/entrega-01-fundamentos-y-riesgos/documento/desarrollo-secciones-1-3.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf
- `R17 Indisponibilidad del portal por tráfico automatizado` --references--> `Bot automatizado`  [INFERRED]
  entregas/entrega-01-fundamentos-y-riesgos/documento/desarrollo-secciones-1-3.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Cadena de compromiso hacia los expedientes de las personas protegidas** — entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_a12, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_a04, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_a07, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_a14 [EXTRACTED 1.00]
- **Componentes de la propuesta integral (8.2)** — guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_act8, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_entorno_org, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_inventario, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_matriz_riesgos, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_medidas_fis_log, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_controles_web, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_controles_bd, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_controles_lan, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_wifi_segura, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_politicas_basicas, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_plan_incidentes, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_c_registro, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_c_backup [EXTRACTED 1.00]
- **Controles prioritarios justificados en 2.5 (MFA, respaldo aislado, DMARC)** — entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_mfa, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_respaldo_321, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_dmarc, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_justificacion_25 [EXTRACTED 1.00]
- **Controles propuestos en el diagrama A1.5** — entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_mfa, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_vpn, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_siem_wazuh, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_c_antivirus, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_respaldo_321, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_c_red_invitados, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_c_vlan, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_c_proteccion_equipos [EXTRACTED 1.00]
- **Riesgos de mayor prioridad (R01 a R06): tres críticos y tres altos de impacto catastrófico** — entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_r01, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_r02, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_r03, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_r04, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_r05, entregas_entrega_01_fundamentos_y_riesgos_documento_desarrollo_secciones_1_3_r06 [EXTRACTED 1.00]
- **Secuencia incremental de las 4 entregas** — entregas_entrega_01_fundamentos_y_riesgos_readme_entrega_1, entregas_entrega_02_seguridad_web_readme_entrega_2, entregas_entrega_03_seguridad_bases_de_datos_readme_entrega_3, entregas_entrega_04_redes_y_propuesta_final_readme_entrega_4 [EXTRACTED 1.00]
- **Tríada CID: confidencialidad, integridad y disponibilidad** — guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_confidencialidad, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_integridad, guia_guia_practica_uea_l_ufpti_015_1_seguridad_informatica_disponibilidad [EXTRACTED 1.00]

## Communities (21 total, 1 thin omitted)

### Community 0 - "Entrega 3: Seguridad en bases de datos"
Cohesion: 0.17
Nodes (17): Entrega 3: Seguridad en bases de datos, Modelo de datos (diagrama entidad-relación), Scripts SQL de usuarios, privilegios, respaldo y restauración, Esquema de control de acceso a la base de datos, Actividad 5: Seguridad en bases de datos, Base de datos del caso, Auditoría de accesos, Integridad de registros (+9 more)

### Community 1 - "Actividad 6: Seguridad en redes LAN e inalámbricas"
Cohesion: 0.14
Nodes (18): Actividad 6: Seguridad en redes LAN e inalámbricas, Desactivación de configuraciones inalámbricas inseguras, Seguridad de puertos, Ubicación de puntos de acceso y control de cobertura, WPA2/WPA3 (cifrado inalámbrico), Comparativa de configuraciones inalámbricas inseguras y seguras, Conexiones no controladas, Uso de contraseñas débiles (+10 more)

### Community 2 - "Actividad 8: Propuesta integral de seguridad informática"
Cohesion: 0.33
Nodes (4): Conceptos básicos de seguridad aplicados al caso (2.1), Glosario del NIST (Computer Security Resource Center), Actividad 2: Fundamentos, modelos y estándares de seguridad, Actividad 8: Propuesta integral de seguridad informática

### Community 3 - "Diez medidas de seguridad física y lógica del caso (M01 a M10)"
Cohesion: 0.12
Nodes (33): Información de seguridad ciudadana (ACT-15), SPF, DKIM y DMARC para el correo institucional, Hoja de ruta de tratamiento en horizontes de 0-30 días, 1-3 meses y 3-6 meses, Diez medidas de seguridad física y lógica del caso (M01 a M10), Autenticación multifactor (MFA), R01 Robo de credenciales por phishing, R02 Ransomware, R03 Acceso no autorizado o divulgación por un usuario interno (+25 more)

### Community 4 - "Diagrama general del entorno tecnológico"
Cohesion: 0.33
Nodes (6): Canva, Diagrama general del entorno tecnológico, Diagrama final de la solución de seguridad, Lucidchart, PowerPoint, Visio

### Community 5 - "Desarrollo de las secciones 1 a 3 (Entrega 01)"
Cohesion: 0.07
Nodes (54): CIS Controls v8, grupo de implementación 1 (56 de 153 salvaguardas), Center for Internet Security: CIS Controls v8 y folleto de grupos de implementación, Subcategorías de NIST CSF 2.0 aplicadas al caso (GV, ID, PR, DE, RS, RC), Desarrollo de las secciones 1 a 3 (Entrega 01), EGSI, Esquema Gubernamental de Seguridad de la Información (Acuerdo MINTEL-MINTEL-2024-0003), Evidencia A1.4-inventario-activos.xlsx (inventario y clasificación CID), Evidencia A2.4-tabla-activo-control.xlsx, Evidencia A3.3-matriz-riesgos.xlsx (matriz, mapa de calor y priorización) (+46 more)

### Community 6 - "Entorno, activos y conectividad"
Cohesion: 0.09
Nodes (35): Servidor de directorio y archivos (ACT-04), NAS de respaldo (ACT-06), Directorio de cuentas y credenciales (ACT-12), Certificados de firma electrónica (ACT-13), Expedientes de medidas administrativas de protección (ACT-14), Red LAN de la sede (ACT-20), Red inalámbrica (ACT-21), Firewall perimetral y enlace a internet (ACT-22) (+27 more)

### Community 7 - "Estructura común de cada entrega"
Cohesion: 0.25
Nodes (7): Carpeta documento/: informe de avance, Carpeta evidencias/: diagramas, matrices, scripts y capturas, Carpeta guion-video/: guion cronometrado, Carpeta presentacion/: diapositivas de apoyo, Formato del guion: Tiempo, Sección, Narración y En pantalla, Duración de los videos parciales: por definir, Estructura común de cada entrega

### Community 8 - "Amenazas y ataques"
Cohesion: 0.22
Nodes (16): Amenazas internas y externas del caso (T01 a T12), Verizon Data Breach Investigations Report 2025, ENISA Threat Landscape 2024, Datos generados con su razón de plausibilidad (G01 a G27), Accesos no autorizados, Actividad 3: Gestión del riesgo, amenazas y vulnerabilidades, Ataques a bases de datos, Ataques a servicios web (+8 more)

### Community 9 - "Tráfico, monitoreo y logs"
Cohesion: 0.20
Nodes (11): Actividad 7: Análisis de tráfico, monitoreo y evidencias técnicas, Capturas de tráfico de red, Interpretación del tráfico observado, Revisión de logs y monitoreo, ARP, DHCP, DNS, HTTP (+3 more)

### Community 10 - "Perfiles de atacantes"
Cohesion: 0.42
Nodes (9): Perfiles de atacantes aplicados al caso, Actor oportunista, Atacante externo, Bot automatizado, Ciberdelincuente, Competidor desleal, Usuario interno malintencionado, Usuario interno negligente (+1 more)

### Community 11 - "generar_evidencias.py"
Cohesion: 0.12
Nodes (14): calcular(), celda(), encabezado(), guardar(), hoja_notas(), inyectar(), leer_tablas(), libro_a14() (+6 more)

### Community 12 - "exportar_informe_word.py"
Cohesion: 0.10
Nodes (12): ancho_util(), celdas(), configurar_seccion(), hipervinculo(), imagen(), inline(), no_partir_fila(), poner_fuente_emoji() (+4 more)

### Community 13 - "generar_presentacion.js"
Cohesion: 0.12
Nodes (11): dot(), fs, guion, KIND, path, pptxgen, pres, ROOT (+3 more)

### Community 14 - "Controles de desarrollo seguro"
Cohesion: 0.15
Nodes (15): BD de atenciones ciudadanas y medidas de protección (ACT-07), R04 Ataque a la base de datos (inyección SQL), R18 Acceso no autorizado a expedientes del personal, Protección de API, Control de autenticación, Consultas preparadas, Protección de cookies, Manejo seguro de errores (+7 more)

### Community 15 - "Entrega 2: Seguridad web"
Cohesion: 0.23
Nodes (14): Entrega 2: Seguridad web, Actividad 4: Seguridad para sistemas web, Aplicación web del caso, Arquitectura web propuesta, Burp Suite Community, HTTPS/TLS, DVWA, OWASP Juice Shop (+6 more)

### Community 16 - "Guía de Prácticas #01 de Seguridad Informática"
Cohesion: 0.21
Nodes (12): Clasificación CID del caso en escala de 1 a 3, Actividad 1: Caracterización del entorno organizacional y activos, Actividad 9: Presentación final del proyecto, Clasificación de activos por confidencialidad, integridad y disponibilidad, Entorno organizacional del caso (ficticio o realista), Guía de Prácticas #01 de Seguridad Informática, Inventario de activos de información, Kali Linux (+4 more)

### Community 17 - "Repositorio del proyecto de la Guía #01"
Cohesion: 0.29
Nodes (4): Equipo de trabajo: definido (tres integrantes y docente), Organización del caso: Gobernación de Napo (caso de estudio institucional), Estado del proyecto, Repositorio del proyecto de la Guía #01

### Community 18 - "Entrega 4: Redes LAN/Wi-Fi y propuesta final"
Cohesion: 0.27
Nodes (10): Entrega 4: Redes LAN/Wi-Fi y propuesta final, Asignatura Seguridad Informática, Carrera de Ingeniería en Telecomunicaciones e Informática, Plan básico de respuesta ante incidentes, Políticas básicas de seguridad, Describir conceptos, modelos y estándares (resultado de aprendizaje), Diseñar seguridad para redes LAN e inalámbricas (resultado de aprendizaje), Evaluar amenazas y riesgos en sistemas y bases de datos (resultado de aprendizaje) (+2 more)

### Community 19 - "OWASP (buenas prácticas de seguridad web)"
Cohesion: 0.25
Nodes (8): OWASP (buenas prácticas de seguridad web), OWASP: control de acceso roto, OWASP: fallas de autenticación, OWASP: componentes vulnerables, OWASP: configuración insegura, OWASP: exposición de datos sensibles, OWASP: fallas de registro y monitoreo, OWASP: Cross-Site Scripting (XSS)

## Knowledge Gaps
- **47 isolated node(s):** `R16 Exposición de documentos impresos`, `Burp Suite Community`, `Protección de API`, `Protección de cookies`, `Integridad de registros` (+42 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 89 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Entrega 1: Fundamentos y riesgos` connect `Desarrollo de las secciones 1 a 3 (Entrega 01)` to `Entrega 3: Seguridad en bases de datos`, `Actividad 8: Propuesta integral de seguridad informática`, `Diez medidas de seguridad física y lógica del caso (M01 a M10)`, `Diagrama general del entorno tecnológico`, `Entorno, activos y conectividad`, `Estructura común de cada entrega`, `Amenazas y ataques`, `Entrega 2: Seguridad web`, `Guía de Prácticas #01 de Seguridad Informática`, `Repositorio del proyecto de la Guía #01`, `Entrega 4: Redes LAN/Wi-Fi y propuesta final`?**
  _High betweenness centrality (0.127) - this node is a cross-community bridge._
- **What connects `R16 Exposición de documentos impresos`, `Burp Suite Community`, `Protección de API` to the rest of the system?**
  _47 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Actividad 6: Seguridad en redes LAN e inalámbricas` be split into smaller, more focused modules?**
  _Cohesion score 0.13725490196078433 - nodes in this community are weakly interconnected._
- **Why does `Desarrollo de las secciones 1 a 3 (Entrega 01)` connect `Desarrollo de las secciones 1 a 3 (Entrega 01)` to `Actividad 8: Propuesta integral de seguridad informática`, `Diez medidas de seguridad física y lógica del caso (M01 a M10)`, `Entorno, activos y conectividad`, `Amenazas y ataques`, `Perfiles de atacantes`, `Guía de Prácticas #01 de Seguridad Informática`, `Repositorio del proyecto de la Guía #01`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Should `Diez medidas de seguridad física y lógica del caso (M01 a M10)` be split into smaller, more focused modules?**
  _Cohesion score 0.11806543385490754 - nodes in this community are weakly interconnected._
- **Why does `Entrega 4: Redes LAN/Wi-Fi y propuesta final` connect `Entrega 4: Redes LAN/Wi-Fi y propuesta final` to `Entrega 3: Seguridad en bases de datos`, `Actividad 6: Seguridad en redes LAN e inalámbricas`, `Actividad 8: Propuesta integral de seguridad informática`, `Diez medidas de seguridad física y lógica del caso (M01 a M10)`, `Diagrama general del entorno tecnológico`, `Desarrollo de las secciones 1 a 3 (Entrega 01)`, `Entorno, activos y conectividad`, `Estructura común de cada entrega`, `Tráfico, monitoreo y logs`, `Entrega 2: Seguridad web`, `Guía de Prácticas #01 de Seguridad Informática`, `Repositorio del proyecto de la Guía #01`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Should `Desarrollo de las secciones 1 a 3 (Entrega 01)` be split into smaller, more focused modules?**
  _Cohesion score 0.07244843997884717 - nodes in this community are weakly interconnected._