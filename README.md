# Seguridad Informática: Guía de Prácticas #01

**Universidad Estatal Amazónica (UEA)**, carrera de Ingeniería en Tecnología de Información
**Asignatura:** Seguridad Informática (código UEA-L-UFPTI-015)
**Estudiantes:** Grefa Calapucha Johnny Guillermo; Gutierres Arrobo Maria Fernanda; Toala Columba Estefany Gabriela
**Docente:** Fernandez Sanchez Edwin Gustavo
**Guía oficial:** [guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf](guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf)

---

## Estado del proyecto

| Aspecto | Estado |
|---|---|
| Guía analizada | ✅ Hecho (este documento) |
| Estructura de entregas ([entregas/](entregas/)) | ✅ Creada: 4 etapas con sus carpetas y su README. Todavía sin contenido técnico. |
| **Organización** | ✅ **Definida:** Gobernación de Napo (caso de estudio institucional), entidad pública real de la provincia de Napo, Ecuador. Solo se usa información pública; el entorno técnico se analiza sobre una réplica simulada. |
| Equipo de trabajo (individual o hasta 3 personas) | ✅ Definido: Grefa Calapucha Johnny Guillermo, Gutierres Arrobo Maria Fernanda y Toala Columba Estefany Gabriela. Docente: Fernandez Sanchez Edwin Gustavo. |
| Entrega 1: Fundamentos y riesgos | 🔄 En desarrollo: informe (Markdown, Word y PDF), evidencias, guion y diapositivas listos. Falta grabar y subir el video. |
| Entrega 2: Seguridad web | ⏳ Sin iniciar |
| Entrega 3: Seguridad en bases de datos | ⏳ Sin iniciar |
| Entrega 4: Redes LAN/Wi-Fi y propuesta final (incluye el informe final y el video de 10 a 15 minutos) | ⏳ Sin iniciar |

> **Próximo paso:** revisar el borrador de las secciones 1 a 3 ([entrega 1](entregas/entrega-01-fundamentos-y-riesgos/README.md)) y pasarlo al informe de avance en formato UEA. Después, definir el escenario de aplicación web y de base de datos del caso para las entregas 2 y 3.

---

## 1. Ficha de la práctica

| Campo | Valor |
|---|---|
| Unidad de organización curricular | Profesional |
| Unidad donde se ubica | Unidad 4: Seguridad en redes LAN e inalámbricas (aunque la práctica integra **todas** las unidades) |
| N.º de práctica | 1 |
| Duración | 32 horas |
| Tipo | Prácticas experimentales de escritorio |
| Modalidad | Individual o grupal, **máximo 3 personas** |
| Periodo de trabajo | Semanas 1 a 15 |
| Entrega | **Al finalizar la semana 16**: informe y video, por el Aula Virtual (Moodle) |

**Título:** *Diseño, análisis y evaluación de un esquema integral de seguridad informática para sistemas web, bases de datos y redes LAN e inalámbricas en un entorno organizacional controlado.*

## 2. Objetivo y resultados de aprendizaje

El objetivo es desarrollar una práctica continua que cubra los cuatro resultados de aprendizaje de la asignatura:

1. **Describir** los conceptos, objetivos, modelos, estándares y componentes de la seguridad informática.
2. **Aplicar** principios de seguridad en el diseño de sistemas web seguros.
3. **Evaluar** amenazas y riesgos en sistemas informáticos y bases de datos.
4. **Diseñar** soluciones de seguridad para redes LAN e inalámbricas.

Todo se hace con herramientas digitales, simuladores y laboratorios virtuales **en entornos controlados**.

## 3. Reglas éticas y legales (obligatorias)

La guía insiste en este punto varias veces:

- **No** se puede probar, escanear, acceder ni intervenir **ningún sistema real sin autorización expresa**.
- Los laboratorios vulnerables (OWASP Juice Shop, DVWA, WebGoat) se usan **solo en entornos propios o autorizados** y con fines educativos.
- La captura de tráfico (Wireshark) se hace en una red **propia, simulada o autorizada**.
- Los hallazgos de la revisión web se explican **de forma general**.

> Esto también pesa en la elección de la organización: si es una empresa **real**, no se puede analizar su infraestructura real sin permiso. El análisis técnico debe hacerse sobre una **réplica simulada** de su entorno.

## 4. Estructura obligatoria del informe (formato UEA)

| Sección | Qué debe contener |
|---|---|
| **Introducción** | Fundamentación teórica, antecedentes y justificación. **Citas de autores con no más de 5 años de antigüedad.** |
| **Desarrollo** | Actividades realizadas, escenarios (escritorio, espacios abiertos, instalaciones), ubicación y procedimientos. |
| **Resultados** | Resultados de cada actividad de la guía. |
| **Conclusiones** | Hallazgos más relevantes, redactados de forma precisa, concisa y clara, en relación con el objetivo. |
| **Bibliografía** | **Norma APA 7.ª edición.** Referencias de más de 5 años solo en casos excepcionales. |
| **Anexos** | Fotografías, capturas de pantalla y enlaces que evidencien el trabajo. |

## 5. Análisis detallado de las actividades

### Actividad 1: Caracterización del entorno organizacional y activos de información

- **1.1** Elegir una organización ficticia o realista: institución educativa, empresa comercial, entidad pública, clínica, cooperativa, oficina administrativa, campus o pequeña empresa tecnológica.
- **1.2** Describir el contexto: nombre (ficticio), actividad principal, número aproximado de usuarios, áreas o departamentos, servicios tecnológicos, sistemas de información, conectividad interna y externa, y necesidades de protección.
- **1.3** Identificar los activos: equipos, servidores, bases de datos, aplicaciones web, sistemas de autenticación, información sensible, redes LAN e inalámbricas, dispositivos móviles y nube (si aplica).
- **1.4** Clasificar los activos según **confidencialidad, integridad y disponibilidad (CID)**.
- **1.5** Elaborar un **diagrama general** del entorno (Draw.io, Lucidchart, Visio, PowerPoint o Canva) con usuarios, áreas, LAN, Wi-Fi, servidores, base de datos, aplicación web, internet y elementos de seguridad.

**Entregables:** ficha de la organización, inventario de activos, tabla de clasificación CID y diagrama del entorno actual.

### Actividad 2: Fundamentos, modelos y estándares

- **2.1** Aplicar al caso los conceptos de confidencialidad, integridad, disponibilidad, autenticación, autorización, trazabilidad, no repudio y continuidad.
- **2.2** Relacionar el caso con **ISO/IEC 27001**, **ISO/IEC 27002**, el **Marco de Ciberseguridad NIST**, buenas prácticas de gestión de riesgos y políticas internas.
- **2.3** Identificar medidas de seguridad **físicas y lógicas**: acceso físico, protección de equipos, respaldos, antivirus o EDR, actualizaciones, contraseñas, políticas de usuarios, registro de eventos, segmentación y cifrado.
- **2.4** Elaborar una tabla **activo → amenaza → vulnerabilidad → impacto → control recomendado**.

**Entregables:** marco conceptual aplicado, cuadro de relación con estándares, listado de controles y tabla activo-amenaza-control.

### Actividad 3: Gestión del riesgo, amenazas y vulnerabilidades

- **3.1** Amenazas internas y externas: malware, phishing, accesos no autorizados, pérdida de información, robo de credenciales, ingeniería social, errores humanos, fallas de configuración, ataques web, ataques a bases de datos e interceptación inalámbrica.
- **3.2** Perfiles de atacante: interno negligente, interno malintencionado, externo, ciberdelincuente, bot, competidor desleal y oportunista.
- **3.3** **Matriz de riesgos**: activo, amenaza, vulnerabilidad, probabilidad, impacto, nivel de riesgo y tratamiento.
- **3.4** **Priorizar** los riesgos, justificando cuáles requieren atención inmediata y cuáles se gestionan con controles preventivos, correctivos o de monitoreo.

**Entregables:** catálogo de amenazas, perfiles de atacante, matriz de riesgos (probabilidad × impacto) y priorización justificada.

### Actividad 4: Seguridad en sistemas web

- **4.1** Definir una aplicación web de la organización: portal, matrículas, tienda en línea, citas, intranet, panel administrativo, API o sistema de consulta.
- **4.2** Describir la arquitectura: cliente, servidor web, servidor de aplicaciones, base de datos, autenticación, sesiones, API, HTTPS y roles.
- **4.3** Identificar la **superficie de ataque**: login, registro, panel administrativo, parámetros de URL, subida de archivos, API, cookies, sesiones y conexión a la base de datos.
- **4.4** Analizar vulnerabilidades según **OWASP**: inyección, fallas de autenticación, control de acceso roto, exposición de datos, configuración insegura, XSS, componentes vulnerables y fallas de registro.
- **4.5** Usar, si está disponible, un laboratorio controlado: **OWASP Juice Shop, DVWA o WebGoat**.
- **4.6** Hacer una revisión básica con **OWASP ZAP**, Burp Suite Community, herramientas del navegador o listas de verificación, con **capturas de pantalla** y explicación general de los hallazgos.
- **4.7** Proponer controles de desarrollo seguro: validación de entradas, consultas preparadas, autenticación, sesiones, roles, cookies seguras, HTTPS, manejo de errores, registro y protección de API.

**Entregables:** diagrama de la arquitectura web, mapa de la superficie de ataque, análisis OWASP, capturas del laboratorio y de ZAP, y lista de controles.

### Actividad 5: Seguridad en bases de datos

- **5.1** Definir una base de datos del caso: usuarios, clientes, estudiantes, productos, transacciones, historiales, inventario o registros.
- **5.2** Identificar activos y riesgos: datos sensibles, credenciales, datos personales, registros financieros o académicos, historiales y configuraciones.
- **5.3** Diseñar el **control de acceso**: administradores, operativos y de consulta, con roles y privilegios, **mínimo privilegio** y sin permisos innecesarios.
- **5.4** Implementar o describir en MySQL, PostgreSQL, MariaDB, SQLite o phpMyAdmin: creación de usuarios, `GRANT`, `REVOKE`, contraseñas seguras, respaldo, restauración y auditoría.
- **5.5** Analizar la **inyección SQL de forma conceptual y preventiva**, con medidas de mitigación: validación, consultas preparadas, procedimientos almacenados seguros, control de errores, privilegios limitados y monitoreo.
- **5.6** Proponer controles avanzados: cifrado, integridad, auditoría, monitoreo, respaldo periódico, recuperación, hardening y separación entre desarrollo y producción.

**Entregables:** modelo de datos, matriz de roles y privilegios, scripts SQL con capturas, prueba de respaldo y restauración, y análisis de inyección SQL.

### Actividad 6: Seguridad en redes LAN e inalámbricas

- **6.1** Diseñar o simular la LAN en **Cisco Packet Tracer**, GNS3, EVE-NG o Draw.io.
- **6.2** Topología: router, switch, equipos finales, servidor, punto de acceso, segmentos, VLAN, firewall o ACL e internet simulado.
- **6.3** Amenazas LAN: acceso no autorizado, conexiones no controladas, puertos inseguros, falta de segmentación, tráfico no monitoreado, contraseñas débiles, equipos sin actualizar, configuraciones por defecto y propagación de malware.
- **6.4** Controles LAN: VLAN, ACL, contraseñas seguras, desactivar servicios innecesarios, *port security*, monitoreo, registro de eventos y hardening.
- **6.5** Red inalámbrica segura: SSID, autenticación, **WPA2/WPA3**, contraseña robusta, **red de invitados separada**, ubicación de AP, cobertura, firmware y desactivar configuraciones inseguras.
- **6.6** **Comparar** configuraciones Wi-Fi inseguras y seguras: red abierta, cifrado débil, contraseñas compartidas, **WPS habilitado** y falta de segmentación.

**Entregables:** archivo `.pkt` (u otro), topología con VLAN y ACL, configuraciones aplicadas, cuadro comparativo Wi-Fi y capturas.

### Actividad 7: Análisis de tráfico, monitoreo y evidencias

- **7.1** Observar tráfico con **Wireshark**, el modo simulación del simulador o registros del sistema, siempre en un entorno propio, simulado o autorizado.
- **7.2** Capturar o analizar ARP, ICMP, DNS, HTTP, HTTPS/TLS, DHCP, autenticación y tráfico del simulador.
- **7.3** Interpretar cada captura: origen, destino, protocolo, tipo de paquete, puerto, riesgo asociado y recomendación.
- **7.4** Complementar, si es posible, con **Wazuh**, logs del sistema operativo, del servidor web o de la base de datos.
- **7.5** Presentar capturas claras con explicación técnica.

**Entregables:** archivos `.pcapng`, tabla de interpretación por protocolo (destacando, por ejemplo, HTTP en texto plano frente a HTTPS cifrado) y evidencias de logs.

### Actividad 8: Propuesta integral de seguridad

- **8.1** Integrar los resultados anteriores en una propuesta para la organización.
- **8.2** La propuesta debe incluir: escenario, inventario de activos, matriz de riesgos, controles físicos, lógicos, web, de base de datos, LAN e inalámbricos, políticas básicas, monitoreo, respaldo y recuperación, y un **plan básico de respuesta ante incidentes**.
- **8.3** Elaborar el **diagrama final** de la solución con los controles incorporados.
- **8.4** Justificar el aporte a confidencialidad, integridad, disponibilidad, trazabilidad y continuidad.

**Entregables:** documento de la propuesta, diagrama final (comparable con el de la actividad 1.5) y plan de respuesta ante incidentes.

### Actividad 9: Presentación final

- **9.1** Informe final en formato UEA.
- **9.2** Video o exposición virtual de **10 a 15 minutos** que muestre: escenario, activos, matriz de riesgos, análisis web, análisis de base de datos, diseño LAN y Wi-Fi, evidencias de herramientas, propuesta y conclusiones.
- **9.3** Anexos: diagramas, capturas, matrices, tablas de controles, evidencias de simuladores y de herramientas, y **enlace del video con permisos de acceso habilitados**.

## 6. Herramientas sugeridas por la guía

| Área | Herramientas |
|---|---|
| Diagramación | Draw.io, Lucidchart, Visio, PowerPoint, Canva |
| Simulación de red | Cisco Packet Tracer, GNS3, EVE-NG |
| Seguridad web | OWASP ZAP, Burp Suite Community, OWASP Juice Shop, DVWA, WebGoat |
| Bases de datos | MySQL, PostgreSQL, MariaDB, SQLite, phpMyAdmin |
| Tráfico y monitoreo | Wireshark, Wazuh, logs del sistema |
| Distribución | Kali Linux (o equivalentes) |

> La tabla "Herramientas a utilizar" del PDF viene vacía, así que la elección queda a criterio del estudiante.

## 7. Hoja de ruta propuesta (semanas 1 a 16)

La guía solo fija que las actividades van de la semana 1 a la 15 y la entrega en la 16. La distribución por semanas es una **propuesta**:

| Semanas | Entrega | Fase | Actividades | Hito |
|---|---|---|---|---|
| 1 a 2 | 1 | Definición del caso | Organización elegida: Gobernación de Napo (caso de estudio institucional); actividad 1 completa | Ficha, inventario de activos y diagrama inicial |
| 3 a 4 | 1 | Fundamentos | Actividad 2 | Tabla activo-amenaza-control y relación con ISO y NIST |
| 5 a 6 | 1 | Riesgos | Actividad 3 | Matriz de riesgos priorizada. **Cierre de la entrega 1** |
| 7 a 9 | 2 | Web | Actividad 4 (preparar el laboratorio Juice Shop o DVWA y ZAP) | Análisis OWASP con capturas. **Cierre de la entrega 2** |
| 10 a 11 | 3 | Base de datos | Actividad 5 | Scripts SQL, roles, respaldo y restauración. **Cierre de la entrega 3** |
| 12 a 13 | 4 | Redes | Actividad 6 | Topología en Packet Tracer con VLAN, ACL y Wi-Fi segura |
| 14 | 4 | Tráfico | Actividad 7 | Capturas de Wireshark interpretadas |
| 15 | 4 | Integración | Actividad 8 | Propuesta integral y diagrama final |
| 16 | 4 | Entrega final | Actividad 9 | **Informe y video subidos a Moodle** |

**Tareas transversales durante todo el periodo:**
- Recopilar bibliografía reciente (2021 en adelante) en APA 7.
- Guardar cada evidencia en la carpeta de su entrega, con el prefijo del subpunto de la guía (ver la sección 8).
- Redactar el informe por secciones a medida que avanza cada actividad, sin dejarlo todo para el final.

## 8. Entregas y estructura de carpetas

El trabajo se organiza en **4 entregas parciales e incrementales**, alineadas con los bloques de la guía. La guía solo fija la entrega final (cierre de la semana 16); las fechas de las entregas 1 a 3 están por confirmar.

| Entrega | Bloque | Actividades de la guía | Semanas (propuesta) | Carpeta |
|---|---|---|---|---|
| 1 | Fundamentos y riesgos | 1, 2 y 3 | 1 a 6 | [entrega-01-fundamentos-y-riesgos/](entregas/entrega-01-fundamentos-y-riesgos/README.md) |
| 2 | Seguridad web | 4 | 7 a 9 | [entrega-02-seguridad-web/](entregas/entrega-02-seguridad-web/README.md) |
| 3 | Seguridad en bases de datos | 5 | 10 a 11 | [entrega-03-seguridad-bases-de-datos/](entregas/entrega-03-seguridad-bases-de-datos/README.md) |
| 4 | Redes LAN/Wi-Fi y propuesta final | 6, 7, 8 y 9 | 12 a 16 | [entrega-04-redes-y-propuesta-final/](entregas/entrega-04-redes-y-propuesta-final/README.md) |

El README de cada entrega detalla los subpuntos de la guía que cubre, qué va en cada carpeta, las evidencias esperadas y su lista de control.

### Estructura

```
guia/                                      # PDF oficial de la guía
entregas/
├── entrega-01-fundamentos-y-riesgos/
│   ├── README.md                          # Alcance de la entrega
│   ├── documento/                         # Informe de avance (formato UEA)
│   ├── presentacion/                      # Diapositivas de apoyo para exponer
│   ├── guion-video/                       # Guion cronometrado del video
│   ├── evidencias/                        # Diagramas, matrices, scripts y capturas
│   └── herramientas/                      # Scripts que regeneran evidencias, informe y diapositivas
├── entrega-02-seguridad-web/               # Misma estructura
├── entrega-03-seguridad-bases-de-datos/    # Misma estructura
└── entrega-04-redes-y-propuesta-final/     # Misma estructura
```

Las carpetas vacías llevan un archivo `.gitkeep` para que Git las registre. Se puede borrar cuando la carpeta tenga contenido.

### Convenciones

- **Criterio incremental:** cada informe de avance incorpora el de la entrega anterior, con las correcciones recibidas, y añade el bloque nuevo. Así, el documento de la entrega 4 es el informe final completo.
- **Matriz de riesgos única:** se crea en la entrega 1 y cada entrega le añade los riesgos y controles de su bloque.
- **Documento:** formato UEA (Introducción, Desarrollo, Resultados, Conclusiones, Bibliografía en APA 7 y Anexos). Se guarda el archivo editable y su exportación en PDF.
- **Guion del video:** tabla con las columnas *Tiempo*, *Sección*, *Narración* y *En pantalla*.
- **Nombres de evidencias:** empiezan con el subpunto de la guía que las pide, por ejemplo `A1.5-diagrama-entorno.png` o `A3.3-matriz-riesgos.xlsx`. Así cada anexo se puede rastrear hasta su actividad.
- **Video final:** los nueve puntos que exige la actividad 9.2 se reparten entre las entregas, para reutilizar lo grabado al montar el video final.

## 9. Decisiones pendientes

1. **Organización:** ✅ resuelta. Gobernación de Napo (caso de estudio institucional), entidad pública real; solo información pública y una réplica simulada de su entorno técnico.
2. **Equipo:** ¿trabajo individual o grupal (máximo 3)?
3. **Aplicación web del caso** (portal, tienda, citas, etc.) y **motor de base de datos**.
4. **Simulador de red** (se recomienda Cisco Packet Tracer por su facilidad).
5. **Laboratorio web** (OWASP Juice Shop o DVWA, por ejemplo con Docker).
6. **Fechas de las entregas parciales 1 a 3** (la guía solo fija la entrega final, al cierre de la semana 16).
7. **Duración de los videos parciales** (la guía solo fija la del video final: 10 a 15 minutos).

## 10. Criterios clave para no perder puntos

- [ ] Citas de no más de 5 años y bibliografía en APA 7.
- [ ] Todas las secciones del formato UEA presentes.
- [ ] Las 9 actividades cubiertas, con cada subpunto respondido.
- [ ] Cada entrega con su informe, diapositivas, guion y evidencias.
- [ ] Matrices completas, con probabilidad, impacto y nivel de riesgo.
- [ ] Capturas de pantalla de cada herramienta usada (ZAP, gestor de base de datos, Packet Tracer, Wireshark).
- [ ] Diagrama inicial (1.5) y diagrama final (8.3).
- [ ] Video de 10 a 15 minutos con el enlace **abierto**.
- [ ] Ninguna prueba sobre sistemas reales sin autorización.
