# Entrega 4: Redes LAN/Wi-Fi y propuesta final

[← Entrega 3](../entrega-03-seguridad-bases-de-datos/README.md) · [README principal](../../README.md) · [Guía oficial (PDF)](../../guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf)

| Campo | Valor |
|---|---|
| Estado | ⏳ Sin iniciar. Depende de las entregas 1 a 3. |
| Actividades de la guía | 6, 7, 8 y 9 |
| Semanas (propuesta) | 12 a 16 |
| Fecha límite | **Al finalizar la semana 16**: informe y video por el Aula Virtual (Moodle). Es la única fecha que fija la guía. |
| Resultados de aprendizaje | Diseñar soluciones de seguridad para redes LAN e inalámbricas, e integrar los cuatro resultados de la asignatura. |

## Alcance: secciones de la guía

### Actividad 6: Seguridad en redes LAN e inalámbricas

| Subpunto | Qué hay que hacer |
|---|---|
| 6.1 | Diseñar o simular la LAN de la organización en Cisco Packet Tracer, GNS3, EVE-NG, Draw.io u otra herramienta equivalente. |
| 6.2 | Incluir router, switch, equipos finales, servidor, punto de acceso, segmentos de red, VLAN, firewall o reglas de filtrado y conexión a internet simulada. |
| 6.3 | Identificar amenazas de la LAN: acceso no autorizado, conexiones no controladas, puertos inseguros, falta de segmentación, tráfico no monitoreado, contraseñas débiles, equipos sin actualizar, configuraciones por defecto y propagación de malware. |
| 6.4 | Proponer o aplicar controles: VLAN, listas de control de acceso, contraseñas seguras, desactivación de servicios innecesarios, seguridad de puertos, monitoreo, registro de eventos y hardening. |
| 6.5 | Diseñar la red inalámbrica segura: SSID, autenticación, WPA2 o WPA3, contraseña robusta, red de invitados separada, ubicación de puntos de acceso, cobertura, firmware y desactivación de configuraciones inseguras. |
| 6.6 | Comparar configuraciones inalámbricas inseguras y seguras: red abierta, cifrado débil, contraseñas compartidas, WPS habilitado y falta de segmentación. |

### Actividad 7: Análisis de tráfico, monitoreo y evidencias técnicas

| Subpunto | Qué hay que hacer |
|---|---|
| 7.1 | Observar tráfico con Wireshark, el simulador o registros del sistema, en un entorno propio, simulado o autorizado. |
| 7.2 | Capturar o analizar ARP, ICMP, DNS, HTTP, HTTPS/TLS, DHCP, tráfico de autenticación y tráfico generado en el simulador. |
| 7.3 | Interpretar cada captura: origen, destino, protocolo, tipo de paquete, puerto, riesgo asociado y recomendación. |
| 7.4 | Complementar con Wazuh o con logs del sistema operativo, del servidor web o de la base de datos. Se pueden reutilizar los guardados en las entregas 2 y 3. |
| 7.5 | Presentar capturas claras con una explicación técnica. |

### Actividad 8: Propuesta integral de seguridad informática

| Subpunto | Qué hay que hacer |
|---|---|
| 8.1 | Integrar los resultados de todas las actividades anteriores. |
| 8.2 | Redactar la propuesta con los 13 componentes de la tabla de más abajo. |
| 8.3 | Elaborar el diagrama final de la solución, con los controles incorporados. |
| 8.4 | Justificar el aporte de la propuesta a la confidencialidad, integridad, disponibilidad, trazabilidad y continuidad. |

### Actividad 9: Presentación final del proyecto

| Subpunto | Qué hay que hacer |
|---|---|
| 9.1 | Redactar el informe final en el formato de la UEA. |
| 9.2 | Preparar el video o exposición virtual de 10 a 15 minutos. |
| 9.3 | Completar los anexos: diagramas, capturas, matrices, tablas de controles, evidencias de simuladores y de herramientas, y el enlace del video con permisos de acceso habilitados. |

## Componentes de la propuesta (8.2) y de dónde salen

| Componente | Origen |
|---|---|
| Descripción del escenario | Entrega 1 (1.2) |
| Inventario básico de activos | Entrega 1 (1.3 y 1.4) |
| Matriz de riesgos | Entrega 1 (3.3), ampliada en las entregas 2, 3 y 4 |
| Controles físicos | Entrega 1 (2.3) |
| Controles lógicos | Entrega 1 (2.3) |
| Controles para la aplicación web | Entrega 2 (4.7) |
| Controles para la base de datos | Entrega 3 (5.3 a 5.6) |
| Controles para la red LAN | Esta entrega (6.4) |
| Controles para la red inalámbrica | Esta entrega (6.5) |
| Políticas básicas de seguridad | Nuevo en esta entrega |
| Recomendaciones de monitoreo | Esta entrega (actividad 7) |
| Recomendaciones de respaldo y recuperación | Entrega 3 (5.4 y 5.6), extendidas a toda la organización |
| Plan básico de respuesta ante incidentes | Nuevo en esta entrega |

## Puntos obligatorios del video final (9.2)

El guion debe cubrir los nueve puntos en 10 a 15 minutos. Lo grabado en los videos de las entregas anteriores se puede reutilizar.

| Punto | Origen |
|---|---|
| Escenario organizacional | Entrega 1 |
| Activos de información | Entrega 1 |
| Matriz de riesgos | Entrega 1 (versión consolidada) |
| Análisis de seguridad web | Entrega 2 |
| Análisis de seguridad en base de datos | Entrega 3 |
| Diseño o simulación LAN e inalámbrica | Esta entrega |
| Evidencias de las herramientas utilizadas | Entregas 2, 3 y 4 |
| Propuesta integral de seguridad | Esta entrega |
| Conclusiones generales | Esta entrega |

## Qué va en cada carpeta

| Carpeta | Contenido |
|---|---|
| [documento/](documento/) | **Informe final** en formato UEA (9.1): consolida las entregas 1 a 3 y añade las actividades 6, 7 y 8. Es el documento que se sube a Moodle. |
| [presentacion/](presentacion/) | Diapositivas de la exposición final. |
| [guion-video/](guion-video/) | Guion cronometrado del video final de 10 a 15 minutos, con los nueve puntos de la tabla anterior. |
| [evidencias/](evidencias/) | Archivos del simulador, capturas de tráfico, logs y diagramas de la tabla siguiente. |

## Evidencias esperadas

| Subpunto | Evidencia | Nombre sugerido |
|---|---|---|
| 6.1 y 6.2 | Archivo del simulador y captura de la topología | `A6.2-topologia.pkt`, `A6.2-topologia.png` |
| 6.4 | Configuraciones aplicadas (VLAN, ACL, seguridad de puertos) | `A6.4-config-*` |
| 6.5 | Diseño de la red inalámbrica segura | `A6.5-wifi-segura` |
| 6.6 | Cuadro comparativo de configuraciones inalámbricas | `A6.6-comparativo-wifi` |
| 7.2 | Archivos de captura y capturas de pantalla | `A7.2-*.pcapng`, `A7.2-*.png` |
| 7.3 | Tabla de interpretación del tráfico | `A7.3-interpretacion-trafico` |
| 7.4 | Logs o capturas de monitoreo | `A7.4-*` |
| 8.3 | Diagrama final de la solución | `A8.3-diagrama-final` |
| 9.3 | Enlace del video final | `A9.3-enlace-video.txt` |

## Lista de control

- [ ] Subpuntos 6.1 a 9.3 respondidos.
- [ ] Los 13 componentes de la propuesta (8.2) presentes.
- [ ] Diagrama final (8.3) comparable con el diagrama inicial de la entrega 1 (1.5).
- [ ] Informe final con todas las secciones del formato UEA, citas de no más de 5 años y bibliografía en APA 7.
- [ ] Video de 10 a 15 minutos con los nueve puntos de la 9.2.
- [ ] Enlace del video probado en una ventana de incógnito, para confirmar que el acceso está habilitado.
- [ ] Anexos completos (9.3).
- [ ] Informe y video subidos a Moodle antes del cierre de la semana 16.
