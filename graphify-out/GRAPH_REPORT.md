# Graph Report - 2627-SI-Grefa-Calapucha-Johnny-Guillermo  (2026-12-19)

## Corpus Check
- 17 files · ~86,417 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 15, .drawio 2, .pptx 1)

## Summary
- 414 nodes · 954 edges · 13 communities (12 shown, 1 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 23 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6d88e2b0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Actividad 6: Seguridad en redes LAN e inalámbricas
- Entrega 4: Redes LAN/Wi-Fi y propuesta final
- Diez medidas de seguridad física y lógica del caso (M01 a M10)
- Diagrama general del entorno tecnológico
- Desarrollo de las secciones 1 a 3 (Entrega 01)
- Entorno, activos y conectividad
- Perfiles de atacantes
- generar_evidencias.py
- exportar_informe_cpe_uea.py
- generar_presentacion.js
- Controles de desarrollo seguro
- Entrega 2: Seguridad web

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
- `R10 Movimiento lateral en la LAN plana` --treated_by--> `Firewall o reglas de filtrado`  [EXTRACTED]
  entregas/entrega-01-fundamentos-y-riesgos/documento/desarrollo-secciones-1-3.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf
- `R06 Suplantación de autoridades por correo` --references--> `Ingeniería social`  [INFERRED]
  entregas/entrega-01-fundamentos-y-riesgos/documento/desarrollo-secciones-1-3.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf
- `Reparto de los puntos del video final entre entregas` --references--> `Video o exposición virtual final (10 a 15 minutos)`  [EXTRACTED]
  README.md → guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf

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

## Communities (13 total, 1 thin omitted)

### Community 1 - "Actividad 6: Seguridad en redes LAN e inalámbricas"
Cohesion: 0.09
Nodes (30): Amenazas internas y externas del caso (T01 a T12), R11 Malware por descargas o medios extraíbles, Accesos no autorizados, Actividad 3: Gestión del riesgo, amenazas y vulnerabilidades, Actividad 6: Seguridad en redes LAN e inalámbricas, Ataques a bases de datos, Ataques a servicios web, Desactivación de configuraciones inalámbricas inseguras (+22 more)

### Community 2 - "Entrega 4: Redes LAN/Wi-Fi y propuesta final"
Cohesion: 0.07
Nodes (44): Conceptos básicos de seguridad aplicados al caso (2.1), Glosario del NIST (Computer Security Resource Center), Entrega 4: Redes LAN/Wi-Fi y propuesta final, Actividad 1: Caracterización del entorno organizacional y activos, Actividad 2: Fundamentos, modelos y estándares de seguridad, Actividad 7: Análisis de tráfico, monitoreo y evidencias técnicas, Actividad 8: Propuesta integral de seguridad informática, Actividad 9: Presentación final del proyecto (+36 more)

### Community 3 - "Diez medidas de seguridad física y lógica del caso (M01 a M10)"
Cohesion: 0.12
Nodes (29): Diez medidas de seguridad física y lógica del caso (M01 a M10), R02 Ransomware, R03 Acceso no autorizado o divulgación por un usuario interno, Respaldo 3-2-1 con copia fuera de línea o inmutable, Scripts SQL de usuarios, privilegios, respaldo y restauración, Esquema de control de acceso a la base de datos, Actividad 5: Seguridad en bases de datos, Control de acceso físico (+21 more)

### Community 4 - "Diagrama general del entorno tecnológico"
Cohesion: 0.14
Nodes (14): Fuente editable 03_diagrama_general_entorno_inicial.drawio, Firewall o reglas de filtrado, Canva, Diagrama general del entorno tecnológico, Diagrama final de la solución de seguridad, Draw.io, EVE-NG, GNS3 (+6 more)

### Community 5 - "Desarrollo de las secciones 1 a 3 (Entrega 01)"
Cohesion: 0.08
Nodes (54): Información de seguridad ciudadana (ACT-15), CIS Controls v8, grupo de implementación 1 (56 de 153 salvaguardas), Center for Internet Security: CIS Controls v8 y folleto de grupos de implementación, Clasificación CID del caso en escala de 1 a 3, Subcategorías de NIST CSF 2.0 aplicadas al caso (GV, ID, PR, DE, RS, RC), Verizon Data Breach Investigations Report 2025, SPF, DKIM y DMARC para el correo institucional, Desarrollo de las secciones 1 a 3 (Entrega 01) (+46 more)

### Community 6 - "Entorno, activos y conectividad"
Cohesion: 0.10
Nodes (34): Servidor de directorio y archivos (ACT-04), NAS de respaldo (ACT-06), BD de atenciones ciudadanas y medidas de protección (ACT-07), Directorio de cuentas y credenciales (ACT-12), Certificados de firma electrónica (ACT-13), Expedientes de medidas administrativas de protección (ACT-14), Red LAN de la sede (ACT-20), Red inalámbrica (ACT-21) (+26 more)

### Community 10 - "Perfiles de atacantes"
Cohesion: 0.20
Nodes (13): ISO/IEC 27005:2022 (gestión de riesgos de seguridad de la información), Perfiles de atacantes aplicados al caso, R17 Indisponibilidad del portal por tráfico automatizado, R19 Falla de impresoras y escáneres, Actor oportunista, Atacante externo, Bot automatizado, Ciberdelincuente (+5 more)

### Community 11 - "generar_evidencias.py"
Cohesion: 0.12
Nodes (14): calcular(), celda(), encabezado(), guardar(), hoja_notas(), inyectar(), leer_tablas(), libro_a14() (+6 more)

### Community 12 - "exportar_informe_cpe_uea.py"
Cohesion: 0.06
Nodes (35): analizar(), bloques_de(), borde_inferior_celda(), bordes_tabla(), campo(), celdas(), Destino, DestinoDoc (+27 more)

### Community 13 - "generar_presentacion.js"
Cohesion: 0.12
Nodes (11): dot(), fs, guion, KIND, path, pptxgen, pres, ROOT (+3 more)

### Community 14 - "Controles de desarrollo seguro"
Cohesion: 0.10
Nodes (22): R04 Ataque a la base de datos (inyección SQL), R18 Acceso no autorizado a expedientes del personal, Protección de API, Control de autenticación, Consultas preparadas, Protección de cookies, Manejo seguro de errores, Procedimientos almacenados seguros (+14 more)

### Community 15 - "Entrega 2: Seguridad web"
Cohesion: 0.09
Nodes (33): SIEM con Wazuh (propuesto), Entrega 2: Seguridad web, Entrega 3: Seguridad en bases de datos, Modelo de datos (diagrama entidad-relación), Actividad 4: Seguridad para sistemas web, Aplicación web del caso, Arquitectura web propuesta, Base de datos del caso (+25 more)

## Knowledge Gaps
- **47 isolated node(s):** `R16 Exposición de documentos impresos`, `Integridad de registros`, `Separación de ambientes de desarrollo y producción`, `MariaDB`, `MySQL` (+42 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 92 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Entrega 1: Fundamentos y riesgos` connect `Desarrollo de las secciones 1 a 3 (Entrega 01)` to `Actividad 6: Seguridad en redes LAN e inalámbricas`, `Entrega 4: Redes LAN/Wi-Fi y propuesta final`, `Diagrama general del entorno tecnológico`, `Entorno, activos y conectividad`, `Entrega 2: Seguridad web`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **What connects `R16 Exposición de documentos impresos`, `Integridad de registros`, `Separación de ambientes de desarrollo y producción` to the rest of the system?**
  _47 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Actividad 6: Seguridad en redes LAN e inalámbricas` be split into smaller, more focused modules?**
  _Cohesion score 0.09425287356321839 - nodes in this community are weakly interconnected._
- **Why does `Desarrollo de las secciones 1 a 3 (Entrega 01)` connect `Desarrollo de las secciones 1 a 3 (Entrega 01)` to `Actividad 6: Seguridad en redes LAN e inalámbricas`, `Entrega 4: Redes LAN/Wi-Fi y propuesta final`, `Diez medidas de seguridad física y lógica del caso (M01 a M10)`, `Entorno, activos y conectividad`, `Perfiles de atacantes`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Should `Entrega 4: Redes LAN/Wi-Fi y propuesta final` be split into smaller, more focused modules?**
  _Cohesion score 0.07039187227866474 - nodes in this community are weakly interconnected._
- **Why does `Entrega 4: Redes LAN/Wi-Fi y propuesta final` connect `Entrega 4: Redes LAN/Wi-Fi y propuesta final` to `Actividad 6: Seguridad en redes LAN e inalámbricas`, `Diez medidas de seguridad física y lógica del caso (M01 a M10)`, `Diagrama general del entorno tecnológico`, `Desarrollo de las secciones 1 a 3 (Entrega 01)`, `Entrega 2: Seguridad web`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Should `Diez medidas de seguridad física y lógica del caso (M01 a M10)` be split into smaller, more focused modules?**
  _Cohesion score 0.11954022988505747 - nodes in this community are weakly interconnected._