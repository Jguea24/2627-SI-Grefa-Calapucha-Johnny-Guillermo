# Entrega 3: Seguridad en bases de datos

[← Entrega 2](../entrega-02-seguridad-web/README.md) · [README principal](../../README.md) · [Guía oficial (PDF)](../../guia/guia_practica_UEA-L-UFPTI-015_1_Seguridad_Informatica.pdf) · [Entrega 4 →](../entrega-04-redes-y-propuesta-final/README.md)

| Campo | Valor |
|---|---|
| Estado | ⏳ Sin iniciar. Depende de las entregas 1 y 2. |
| Actividades de la guía | 5 |
| Semanas (propuesta) | 10 a 11 |
| Resultado de aprendizaje | Evaluar amenazas y riesgos de sistemas informáticos y bases de datos, y seleccionar controles adecuados para protegerlos. |

## Alcance: actividad 5, Seguridad en bases de datos

| Subpunto | Qué hay que hacer |
|---|---|
| 5.1 | Definir la base de datos del caso: usuarios, clientes, estudiantes, productos, transacciones, historiales, inventario o registros administrativos. Conviene que sea la base de datos de la aplicación web de la entrega 2. |
| 5.2 | Identificar activos, amenazas y riesgos: información sensible, credenciales, datos personales, registros financieros o académicos, historiales y configuraciones críticas. |
| 5.3 | Diseñar el control de acceso: usuarios administradores, operativos y de consulta, roles y privilegios, mínimo privilegio y restricción de permisos innecesarios. |
| 5.4 | Implementar o describir en MySQL, PostgreSQL, MariaDB, SQLite o phpMyAdmin: creación de usuarios, asignación y revocación de privilegios, contraseñas seguras, copias de seguridad, restauración y auditoría. |
| 5.5 | Explicar de forma conceptual y preventiva cómo se produce la inyección SQL, y proponer medidas de mitigación: validación de entradas, consultas preparadas, procedimientos almacenados seguros, control de errores, limitación de privilegios y monitoreo. |
| 5.6 | Proponer controles avanzados: cifrado de datos sensibles, integridad de registros, auditoría, monitoreo, respaldo periódico, recuperación ante fallos, hardening y separación entre desarrollo y producción. |

## Qué va en cada carpeta

| Carpeta | Contenido |
|---|---|
| [documento/](documento/) | Informe de avance en formato UEA: incorpora las entregas 1 y 2 y añade la actividad 5. |
| [presentacion/](presentacion/) | Diapositivas de apoyo: modelo de datos, roles y privilegios, respaldo y restauración, inyección SQL y controles. |
| [guion-video/](guion-video/) | Guion cronometrado. Cubre el punto de la actividad 9.2 sobre el análisis de seguridad en bases de datos. Duración por definir. |
| [evidencias/](evidencias/) | Diagramas, scripts y capturas de la tabla siguiente. |

## Evidencias esperadas

| Subpunto | Evidencia | Nombre sugerido |
|---|---|---|
| 5.1 | Modelo de datos (diagrama entidad-relación) | `A5.1-modelo-datos` |
| 5.2 | Tabla de activos y riesgos de la base de datos | `A5.2-riesgos-bd` |
| 5.3 | Matriz de roles y privilegios | `A5.3-roles-privilegios` |
| 5.4 | Scripts SQL (usuarios, privilegios, respaldo y restauración) y capturas de su ejecución | `A5.4-*.sql`, `A5.4-*.png` |
| 5.6 | Tabla de controles avanzados | `A5.6-controles-bd` |

El subpunto 5.5 se desarrolla en el informe: es un análisis conceptual y preventivo, no una prueba de ataque.

## Relación con otras entregas

- Los riesgos de la base de datos se añaden a la matriz de riesgos.
- Para adelantar la actividad 7.4 (entrega 4): guardar los logs de acceso o de auditoría del motor de base de datos.

## Decisiones pendientes de esta entrega

- Motor de base de datos: MySQL, PostgreSQL, MariaDB o SQLite.

## Lista de control

- [ ] Subpuntos 5.1 a 5.6 respondidos en el informe.
- [ ] Scripts SQL guardados y probados, con capturas.
- [ ] Respaldo y restauración comprobados.
- [ ] Matriz de riesgos actualizada con los riesgos de la base de datos.
- [ ] Citas de no más de 5 años y bibliografía en APA 7.
- [ ] Diapositivas y guion del video listos.
