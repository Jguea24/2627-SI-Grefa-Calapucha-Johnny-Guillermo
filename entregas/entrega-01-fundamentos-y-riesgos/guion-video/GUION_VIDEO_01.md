# Guion cronometrado del video: Entrega 01

**Seguridad Informática UEA-L-UFPTI-015 · Guía de Prácticas #01 · Caso: Gobernación de Napo (caso de estudio institucional)**

> Estado: borrador para revisión, 19 de diciembre de 2026.
> Los textos entre corchetes `[ ]` son datos que debe completar quien presenta. No se inventaron nombres, cargos ni cifras.

## Contenido

1. [Resumen del video](#1-resumen-del-video)
2. [Cuadro de tiempos](#2-cuadro-de-tiempos)
3. [Guion lámina por lámina](#3-guion-lámina-por-lámina)
4. [Notas de grabación](#4-notas-de-grabación)
5. [Qué queda fuera de este video](#5-qué-queda-fuera-de-este-video)

---

## 1. Resumen del video

| Dato | Valor |
|---|---|
| Duración total | 5 min 45 s (dentro del rango de 5 a 7 minutos) |
| Láminas | 10 narradas, de 30 a 35 segundos cada una, más una lámina 11 de fuentes sin narración |
| Riesgo explicado | **R01. Robo de credenciales por phishing** (P4 × I5 = 20, nivel Crítico) ⚪ |
| Tratamiento explicado | Mitigar con M03 (MFA), M07 (filtrado de correo y alertas) y M08 (concienciación antiphishing), plazo de 0 a 30 días |
| Fuente de cada dato | Informe de avance: [INFORME_AVANCE_01.md](../documento/INFORME_AVANCE_01.md); diapositivas: [PRESENTACION_01.pptx](../presentacion/PRESENTACION_01.pptx) |

**Por qué se eligió R01.** Dos riesgos comparten el nivel más alto de la matriz: R01 (phishing) y R02 (ransomware), ambos con 20. Se eligió R01 por tres razones, que son juicio del analista ⚪:

1. Ocupa el primer lugar de la tabla de priorización (3.4), que desempata por costo y esfuerzo.
2. Es el más barato de tratar (costo Bajo, esfuerzo Bajo), lo que encaja con una institución con un solo puesto de analista de TI 🟢.
3. Es la puerta de entrada de otros riesgos: una cuenta robada puede abrir el camino al ransomware (R02).

Si el docente prefiere R02, la estructura de las láminas 7 a 10 se mantiene y solo cambian los datos (fila R02 de la matriz y de la tabla 2.5).

**Etiquetas.** Cada lámina muestra la etiqueta de sus datos: 🟢 público verificado, 🟣 generado, 🟢🟣 mixto, ⚪ juicio del analista.

---

## 2. Cuadro de tiempos

| N.º | Inicio | Fin | Duración | Tema | Palabras del texto |
|---|---|---|---|---|---|
| 1 | 0:00 | 0:30 | 30 s | Presentación y alcance | 62 |
| 2 | 0:30 | 1:05 | 35 s | El caso: Gobernación de Napo | 73 |
| 3 | 1:05 | 1:40 | 35 s | Activos de información y clasificación CID | 63 |
| 4 | 1:40 | 2:15 | 35 s | Entorno tecnológico (diagrama A1.5) | 64 |
| 5 | 2:15 | 2:50 | 35 s | Etiquetado de datos y método | 66 |
| 6 | 2:50 | 3:25 | 35 s | Matriz de riesgos 5×5 y mapa de calor | 60 |
| 7 | 3:25 | 4:00 | 35 s | El riesgo prioritario: R01 | 63 |
| 8 | 4:00 | 4:35 | 35 s | Por qué R01 es el mayor | 74 |
| 9 | 4:35 | 5:10 | 35 s | Tratamiento de R01 | 71 |
| 10 | 5:10 | 5:45 | 35 s | Riesgo residual y cierre | 71 |
| | | | **5 min 45 s** | | 667 |

Ritmo de lectura: 667 palabras en 345 segundos, unas 116 por minuto (60 a 74 palabras por lámina). Es más pausado que el habla corriente, a propósito: deja respirar entre ideas y absorbe pequeños tropiezos sin pasarse de los 7 minutos.

---

## 3. Guion lámina por lámina

### Lámina 1. Presentación y alcance

| Campo | Contenido |
|---|---|
| **Tiempo** | 0:00 a 0:30 (30 s) |
| **En pantalla** | Título «Gestión de riesgos de seguridad de la información: caso Gobernación de Napo». Debajo: los tres integrantes (Grefa Calapucha Johnny Guillermo, Gutierres Arrobo Maria Fernanda, Toala Columba Estefany Gabriela), carrera de Ingeniería en Tecnología de Información, docente Fernandez Sanchez Edwin Gustavo y periodo 2026 - 2027. Logotipo de la UEA solo si se tiene autorización de uso. Franja inferior con la leyenda de etiquetas 🟢 🟣 🟢🟣 ⚪. |
| **Texto a decir** | «Buenos días. Somos Johnny Guillermo Grefa Calapucha, Maria Fernanda Gutierres Arrobo y Estefany Gabriela Toala Columba, estudiantes de la Universidad Estatal Amazónica. Presentamos la Entrega 01 de Seguridad Informática: el caso que analizamos, el riesgo más prioritario y cómo proponemos tratarlo. El trabajo es solo documental: no hicimos escaneos ni pruebas sobre sistemas reales, y todo dato supuesto está marcado como generado.» |
| **Referencia** | Informe: Desarrollo, «Restricciones éticas aplicadas». |

### Lámina 2. El caso: Gobernación de Napo

| Campo | Contenido |
|---|---|
| **Tiempo** | 0:30 a 1:05 (35 s) |
| **En pantalla** | Tres tarjetas grandes: «Entidad pública de la Función Ejecutiva 🟢», «65 servidores públicos en 2025 🟢» y «5 cantones y 20 parroquias rurales 🟢». Abajo, una línea: «Un solo puesto de analista de TI 🟢». |
| **Texto a decir** | «El caso es la Gobernación de la Provincia de Napo, una entidad pública de la Función Ejecutiva. En 2025 contó con 65 servidores públicos y otorgó 166 medidas administrativas de protección. Atiende a cinco cantones y veinte parroquias rurales. Su distributivo de personal contempla un solo puesto de analista de tecnologías de la información. Esa combinación, datos sensibles de ciudadanos y poco personal técnico, es la que vuelve relevante el análisis de seguridad.» |
| **Referencia** | Informe: Introducción, «Antecedentes», y sección 1.1. Fuentes oficiales de la Gobernación (GPN, 2026a, 2026b, 2026c). |

### Lámina 3. Activos de información y clasificación CID

| Campo | Contenido |
|---|---|
| **Tiempo** | 1:05 a 1:40 (35 s) |
| **En pantalla** | Gráfico de barras de la clasificación CID de los 25 activos: 4 críticos, 15 altos, 5 medios, 1 bajo. Resaltar los cuatro críticos: ACT-04 servidor de directorio y archivos, ACT-07 base de datos de atenciones, ACT-12 directorio de cuentas y ACT-14 expedientes de protección. Etiqueta: «Clasificación: juicio del analista ⚪». |
| **Texto a decir** | «Inventariamos veinticinco activos de información en nueve categorías: seis de origen público, nueve mixtos y diez generados. Los clasificamos por confidencialidad, integridad y disponibilidad. Cuatro resultaron críticos: el servidor de directorio y archivos, la base de datos de atenciones, el directorio de cuentas de usuario y los expedientes de las medidas de protección. La clasificación es un juicio nuestro, no un dato oficial.» |
| **Referencia** | Informe: secciones 1.3 y 1.4; evidencia `A1.4-inventario-activos.xlsx`. |

### Lámina 4. Entorno tecnológico

| Campo | Contenido |
|---|---|
| **Tiempo** | 1:40 a 2:15 (35 s) |
| **En pantalla** | Imagen `A1.5-diagrama-entorno.png`, mostrada completa, con un recuadro que resalta el correo y el directorio de cuentas. Rótulo grande: «RÉPLICA SIMULADA 🟣: no es la red real». |
| **Texto a decir** | «Esta es la réplica del entorno tecnológico. Incluye usuarios, áreas, red cableada, Wi-Fi, servidores, base de datos, aplicación web y conexión a internet. Queremos aclarar un punto: la Gobernación no publica sus diagramas internos, así que esta red es una simulación generada para el ejercicio, no un hallazgo sobre la red real. Lo público es el contexto de la institución. Lo técnico es supuesto.» |
| **Referencia** | Informe: sección 1.5; evidencia `A1.5-diagrama-entorno.drawio`, `.svg` y `.png`. |

### Lámina 5. Etiquetado de datos y método

| Campo | Contenido |
|---|---|
| **Tiempo** | 2:15 a 2:50 (35 s) |
| **En pantalla** | Las cuatro etiquetas con su significado en una columna. A la derecha, un flujo de cuatro pasos: «Inventario de activos → Amenazas y vulnerabilidades → Probabilidad × Impacto → Tratamiento y plazo». Cifra destacada: «29 datos públicos y 27 generados, todos con registro de procedencia». |
| **Texto a decir** | «Para no confundir lo oficial con lo supuesto, etiquetamos cada dato. Verde es público verificado, morado es generado, verde y morado es mixto, y blanco es juicio del analista. Cada dato público tiene su fuente y cada dato generado tiene un identificador en el registro de procedencia. El método fue simple: inventariar activos, identificar amenazas y vulnerabilidades, valorar probabilidad por impacto, y definir tratamiento y plazo.» |
| **Referencia** | Informe: Desarrollo, «Etiquetado de datos»; evidencia `05_registro_procedencia_datos.md`. |

### Lámina 6. Matriz de riesgos 5×5 y mapa de calor

| Campo | Contenido |
|---|---|
| **Tiempo** | 2:50 a 3:25 (35 s) |
| **En pantalla** | Mapa de calor 5×5 con los 19 riesgos ubicados por su ID. Colores: Crítico (16 a 25), Alto (10 a 15), Moderado (5 a 9), Bajo (1 a 4). A la derecha, el conteo: «3 críticos · 11 altos · 4 moderados · 1 bajo». Marcar R01 y R02 en la esquina superior. Etiqueta: «P e I: juicio del analista ⚪». |
| **Texto a decir** | «La matriz tiene diecinueve riesgos. El nivel es probabilidad por impacto, ambos de uno a cinco. El resultado: tres críticos, once altos, cuatro moderados y uno bajo. En la esquina superior del mapa están dos riesgos con el nivel máximo de veinte: el ransomware y el robo de credenciales por phishing. Las valoraciones son nuestra estimación, no un dato oficial.» |
| **Referencia** | Informe: sección 3.3; evidencia `A3.3-matriz-riesgos.xlsx` (hojas *Matriz* y *Mapa de calor*). |

### Lámina 7. El riesgo prioritario: R01

| Campo | Contenido |
|---|---|
| **Tiempo** | 3:25 a 4:00 (35 s) |
| **En pantalla** | Ficha de R01 con cuatro bloques: «Activos: ACT-12 directorio de cuentas, ACT-25 correo 🟣», «Amenaza: robo de credenciales por phishing», «Vulnerabilidad: autenticación solo con contraseña y baja concienciación 🟣», «Nivel: 20, Crítico ⚪». Un esquema de tres pasos: «Correo falso → clic y contraseña entregada → acceso al correo y a los archivos». |
| **Texto a decir** | «El riesgo que elegimos explicar es el R01: robo de credenciales por phishing. Afecta al directorio de cuentas y al correo electrónico. Funciona así: llega un correo falso, un funcionario hace clic y entrega su contraseña, y el atacante entra con una cuenta legítima. La vulnerabilidad, en la réplica, es que el acceso solo pide contraseña y la concienciación del personal es baja.» |
| **Referencia** | Informe: sección 3.3, fila R01; sección 3.1 (amenazas). |

### Lámina 8. Por qué R01 es el mayor

| Campo | Contenido |
|---|---|
| **Tiempo** | 4:00 a 4:35 (35 s) |
| **En pantalla** | Cálculo grande: «Probabilidad 4 × Impacto 5 = 20, Crítico ⚪». A la izquierda, justificación de P: «El phishing llega a cualquier buzón varias veces al año». A la derecha, justificación de I: «Una cuenta comprometida da acceso al correo, a los archivos y a la suplantación de autoridades». Abajo, una cita: «La ingeniería social figura entre las amenazas principales (ENISA, 2024) 🟢». |
| **Texto a decir** | «¿Por qué es el mayor? La probabilidad es cuatro: el phishing llega a cualquier buzón varias veces al año y la réplica solo pide contraseña. El impacto es cinco: una cuenta comprometida da acceso al correo, a los archivos y permite suplantar a autoridades. Cuatro por cinco es veinte, nivel crítico. El panorama de amenazas de ENISA 2024 también ubica la ingeniería social entre las amenazas principales. Estos valores son un juicio del analista.» |
| **Referencia** | Informe: sección 3.3, tabla de justificación de probabilidad e impacto; Introducción, «Fundamentación teórica» (ENISA, 2024). |

### Lámina 9. Tratamiento de R01

| Campo | Contenido |
|---|---|
| **Tiempo** | 4:35 a 5:10 (35 s) |
| **En pantalla** | Etiqueta «Tratamiento: Mitigar ⚪». Tres tarjetas: «M03 Autenticación multifactor (MFA)», «M07 Filtrado de correo y alertas de inicios de sesión anómalos», «M08 Concienciación antiphishing». Una línea con los controles de referencia: «ISO/IEC 27002: 5.17, 8.5, 6.3 · CIS v8: 6.3, 6.5, 14.2 · NIST CSF 2.0: PR.AA-03, PR.AT-01». Recuadro lateral: «Descartado: solo capacitación, o una plataforma comercial de identidades». Barra: «Plazo 0–30 días · Costo Bajo · Esfuerzo Bajo». |
| **Texto a decir** | «Decidimos mitigar con tres medidas. Primera, autenticación multifactor en correo, acceso remoto y cuentas administrativas: una contraseña robada deja de bastar. Segunda, filtrado de correo y alertas de inicios de sesión anómalos. Tercera, capacitación antiphishing como complemento. Descartamos la capacitación sola, porque no evita el acceso cuando alguien cae, y la plataforma comercial, porque supera la capacidad de un solo analista. Costo bajo, esfuerzo bajo, plazo de cero a treinta días.» |
| **Referencia** | Informe: sección 2.5 (fila R01) y sección 3.4 (hoja de ruta y plan de tratamiento); anexo B (verificación de identificadores). |

### Lámina 10. Riesgo residual y cierre

| Campo | Contenido |
|---|---|
| **Tiempo** | 5:10 a 5:45 (35 s) |
| **En pantalla** | Comparación de dos casillas del mapa de calor: antes «P4 × I5 = 20, Crítico» y después «P2 × I4 = 8, Moderado ⚪», con una flecha. Debajo, tres conclusiones breves: «Un riesgo crítico baja a moderado con medidas de bajo costo», «Todo es documental y verificable», «Siguiente: análisis web, base de datos y redes (Entregas 2 a 4)». Cierre: «Gracias» y los datos de contacto los correos institucionales de los tres integrantes (eg.toalac@uea.edu.ec, mf.gutierresa@uea.edu.ec, jg.grefac@uea.edu.ec). |
| **Texto a decir** | «Con estas medidas estimamos que el riesgo baja de probabilidad cuatro a dos, y de impacto cinco a cuatro. Pasa de veinte, crítico, a ocho, moderado. Es una estimación nuestra, no una medición. La conclusión es que un riesgo crítico puede reducirse con medidas de bajo costo si se priorizan bien. En las siguientes entregas analizaremos la seguridad web, las bases de datos y las redes. Muchas gracias por su atención.» |
| **Referencia** | Informe: sección 3.4 (plan de tratamiento con riesgo residual); Conclusiones parciales. |

### Lámina 11. Fuentes (sin narración)

| Campo | Contenido |
|---|---|
| **Tiempo** | Opcional: se deja en pantalla 3 a 5 segundos al terminar el cierre, o se omite del video y queda solo en el archivo de diapositivas. No suma al total de 5 min 45 s. |
| **En pantalla** | Cuatro bloques: datos del caso (GPN, 2026a, 2026b, 2026c), amenazas (ENISA, 2024), controles (CIS, 2021; NIST, 2024; ISO/IEC, 2022) y guía y método (UEA, s. f.). |
| **Texto a decir** | Ninguno. |
| **Referencia** | Informe: Bibliografía (referencias completas en APA 7 con enlaces). |

---

## 4. Notas de grabación

- **Qué mostrar.** Solo las láminas de la presentación. No abra sistemas de la Gobernación ni portales institucionales durante la grabación.
- **Qué no mostrar.** Contraseñas, correos personales, datos de funcionarios o ciudadanos. Si muestra la hoja de cálculo, use las imágenes de la presentación y no su correo ni su sesión.
- **Pausas.** Deje un segundo de silencio al cambiar de lámina. Los tiempos del cuadro ya lo incluyen.
- **Ritmo.** Si un texto le queda largo, quite la última oración antes que acelerar. Las oraciones prescindibles son la última de las láminas 2, 5 y 10.
- **Cifras que no debe improvisar.** 65 servidores, 166 medidas, 25 activos, 19 riesgos, nivel 20 y residual 8. Todas están en el informe.
- **Enlace del video.** La guía pide, para la entrega final, incluir el enlace con permisos de acceso habilitados. Este video es solo del bloque de la Entrega 01.

---

## 5. Qué queda fuera de este video

La actividad 9.2 de la guía pide, para el video final de 10 a 15 minutos, también el análisis de seguridad web, el de base de datos, el diseño LAN e inalámbrico, las evidencias de herramientas y la propuesta integral. Esos puntos corresponden a las Entregas 2, 3 y 4. Este guion cubre solo el escenario, los activos, la matriz de riesgos y el tratamiento de un riesgo prioritario.

Este guion describe las láminas, pero **no** crea el archivo de presentación. El archivo `.pptx` no está autorizado todavía.
