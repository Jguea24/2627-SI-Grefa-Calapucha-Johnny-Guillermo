# Entrega 2: Seguridad web

[← Entrega 1](../entrega-01-fundamentos-y-riesgos/README.md) · [README principal](../../README.md) · [Guía oficial (PDF)](../../guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf) · [Entrega 3 →](../entrega-03-seguridad-bases-de-datos/README.md)

| Campo | Valor |
|---|---|
| Estado | ⏳ Sin iniciar. Depende de la entrega 1 (organización y activos). |
| Actividades de la guía | 4 |
| Semanas (propuesta) | 7 a 9 |
| Resultado de aprendizaje | Aplicar principios de seguridad en el diseño de sistemas web seguros. |

## Alcance: actividad 4, Seguridad para sistemas web

| Subpunto | Qué hay que hacer |
|---|---|
| 4.1 | Definir la aplicación web de la organización: portal institucional, matrículas, tienda en línea, citas, intranet, panel administrativo, API o sistema de consulta. |
| 4.2 | Describir la arquitectura: cliente, servidor web, servidor de aplicaciones, base de datos, autenticación, control de sesiones, API, HTTPS y roles de usuario. |
| 4.3 | Identificar la superficie de ataque: inicio de sesión, registro, panel administrativo, parámetros de URL, subida de archivos, API, cookies, sesiones y conexión con la base de datos. |
| 4.4 | Analizar las vulnerabilidades críticas según OWASP: inyección, fallas de autenticación, control de acceso roto, exposición de datos sensibles, configuración insegura, XSS, componentes vulnerables y fallas de registro y monitoreo. |
| 4.5 | Usar, si está disponible, un laboratorio controlado: OWASP Juice Shop, DVWA, WebGoat u otro equivalente. |
| 4.6 | Hacer una revisión básica con OWASP ZAP, Burp Suite Community, herramientas del navegador o listas de verificación, con capturas y una explicación general de los hallazgos. |
| 4.7 | Proponer controles de desarrollo seguro: validación de entradas, consultas preparadas, autenticación, sesiones, roles y permisos, cookies, HTTPS, manejo de errores, registro y monitoreo, y protección de API. |

> **Límite ético:** el laboratorio y la revisión con ZAP o Burp se hacen solo en un entorno propio, por ejemplo en el equipo local o en Docker. Nunca contra sitios reales sin autorización.

## Qué va en cada carpeta

| Carpeta | Contenido |
|---|---|
| [documento/](documento/) | Informe de avance en formato UEA: incorpora el contenido de la entrega 1 y añade la actividad 4. |
| [presentacion/](presentacion/) | Diapositivas de apoyo: aplicación web, arquitectura, superficie de ataque, hallazgos y controles. |
| [guion-video/](guion-video/) | Guion cronometrado. Cubre el punto de la actividad 9.2 sobre el análisis de seguridad web y muestra las herramientas usadas. Duración por definir. |
| [evidencias/](evidencias/) | Diagramas, tablas y capturas de la tabla siguiente. |

## Evidencias esperadas

| Subpunto | Evidencia | Nombre sugerido |
|---|---|---|
| 4.2 | Diagrama de la arquitectura web | `A4.2-arquitectura-web` |
| 4.3 | Mapa de la superficie de ataque | `A4.3-superficie-ataque` |
| 4.4 | Tabla de análisis de vulnerabilidades OWASP | `A4.4-analisis-owasp` |
| 4.5 | Capturas del laboratorio | `A4.5-laboratorio-*.png` |
| 4.6 | Capturas y reporte exportado de ZAP o Burp | `A4.6-revision-*` |
| 4.7 | Tabla de controles de desarrollo seguro | `A4.7-controles-web` |

## Relación con otras entregas

- Los riesgos web identificados se añaden a la matriz de riesgos de la entrega 1.
- La base de datos de la arquitectura (4.2) es la que se trabaja en la entrega 3.
- Para adelantar la actividad 7 (entrega 4): guardar los logs del servidor web del laboratorio y, si es posible, una captura de tráfico que compare HTTP con HTTPS.

## Decisiones pendientes de esta entrega

- Tipo de aplicación web del caso.
- Laboratorio que se usará (Juice Shop, DVWA o WebGoat) y forma de instalarlo.

## Lista de control

- [ ] Subpuntos 4.1 a 4.7 respondidos en el informe.
- [ ] Laboratorio funcionando en un entorno propio.
- [ ] Capturas de la revisión, con la explicación de cada hallazgo.
- [ ] Matriz de riesgos actualizada con los riesgos web.
- [ ] Citas de no más de 5 años y bibliografía en APA 7.
- [ ] Diapositivas y guion del video listos.
