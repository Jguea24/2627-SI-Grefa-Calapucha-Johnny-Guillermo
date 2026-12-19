# Diagrama general del entorno tecnológico: situación inicial (1.5)

| Campo | Detalle |
|---|---|
| Caso de estudio | Gobernación de Napo (caso de estudio institucional) |
| Subpunto de la guía | 1.5 Diagrama general del entorno tecnológico |
| Estado representado | Situación inicial de la réplica: solo lo que existe hoy, sin controles propuestos |
| Archivo editable | `03_diagrama_general_entorno_inicial.drawio` (diagrams.net) |
| Versión con controles propuestos | `A1.5-diagrama-entorno.drawio`, `.svg` y `.png` |

> **Modelo académico, no representa la red real.** La infraestructura de la Gobernación no es pública: los componentes técnicos son una réplica simulada 🟣. Los códigos ACT remiten al inventario de la sección 1.3, y los datos generados se justifican en `05_registro_procedencia_datos.md`.

```mermaid
flowchart TB
    subgraph EXT["Internet y servicios externos"]
        direction LR
        CIU["Ciudadanía 🟢<br/>5 cantones y 20 parroquias rurales"]
        INET(("Internet"))
        PORTAL["Portal web institucional<br/>ACT-09 🟢🟣"]
        X_WAF["✗ Sin firewall de aplicaciones web 🟣"]
        PLAT["Plataformas del Estado<br/>ACT-10, ACT-11 🟢<br/>SITMINT · Quipux · Registro Social"]
        CORREO["Correo y almacenamiento en la nube<br/>ACT-25 🟢🟣"]
        X_MFA["✗ Sin MFA 🟣"]
        X_DMARC["✗ Sin SPF, DKIM ni DMARC 🟣"]
    end

    subgraph SEDE["Sede de la Gobernación, Tena 🟢 · red de la réplica 🟣"]
        FW["✓ Firewall perimetral con UTM<br/>ACT-22 🟣"]
        SW["Switch núcleo · LAN plana<br/>ACT-20 🟣"]
        X_VLAN["✗ Sin segmentación VLAN 🟣"]
        X_SIEM["✗ Sin registro centralizado de eventos 🟣"]

        subgraph SRV["Cuarto de servidores 🟣"]
            AD["Servidor de directorio y archivos<br/>ACT-04, ACT-12 🟣"]
            APP["Servidor de aplicaciones<br/>ACT-05 🟣"]
            BD[("BD de atenciones y<br/>medidas de protección<br/>ACT-07 🟢🟣")]
            NAS["✓ NAS de respaldo, copia diaria<br/>en la misma red · ACT-06 🟣"]
            X_BK["✗ Sin copia externa ni<br/>pruebas de restauración 🟣"]
        end

        subgraph ADM["Áreas administrativas 🟢"]
            DESP["Despacho y unidades de apoyo 🟢<br/>65 servidores públicos 🟢"]
            WS["Estaciones de trabajo ACT-01<br/>e impresoras ACT-03 🟣"]
            AV["✓ Antivirus tradicional 🟣"]
            X_EDR["✗ Sin EDR 🟣"]
            FIRMA["Certificados de firma<br/>ACT-13 🟢🟣"]
        end

        subgraph POL["Intendencia General de Policía 🟢"]
            PERM["Registros de permisos y eventos<br/>ACT-08 🟢🟣"]
            SEG["Información de seguridad ciudadana<br/>ACT-15 🟢"]
        end

        subgraph WIFI["Red inalámbrica ACT-21 🟣"]
            AP["AP Wi-Fi institucional 🟣"]
            WPA2["✓ WPA2 con clave compartida 🟣"]
            X_GUEST["✗ Sin red de invitados aislada 🟣"]
            MOV["Portátiles, teléfonos ACT-24<br/>y visitantes 🟣"]
        end
    end

    subgraph TER["Oficinas territoriales 🟢"]
        OFI["Jefaturas Políticas, Tenencias Políticas<br/>y Comisarías Nacionales 🟢<br/>puestos: 5 + 20 + 5 🟢"]
        EQ["Equipos de oficina<br/>ACT-02 🟢🟣"]
        TEL["Teléfonos móviles<br/>ACT-24 🟣"]
        ENL["Internet comercial o móvil<br/>ACT-23 🟢🟣 · enlace único"]
        X_VPN["✗ Sin VPN hacia la sede 🟣"]
        X_UPS["✗ Sin UPS ni enlace de respaldo 🟣"]
        EXP["Expedientes de medidas<br/>de protección ACT-14 🟢"]
    end

    subgraph LEY["Leyenda"]
        direction LR
        L1["🟢 Público verificado"]
        L2["🟣 Generado"]
        L3["🟢🟣 Mixto"]
        L4["✓ Control existente"]
        L5["✗ Control que NO existe"]
        L6["Modelo académico,<br/>no representa la red real"]
    end

    CIU --- INET
    INET --- PORTAL
    INET --- PLAT
    INET --- CORREO
    INET ---|"enlace de fibra · ISP local 🟣"| FW
    FW --- SW
    SW --- AD
    SW --- APP
    APP --- BD
    AD -->|copias diarias| NAS
    SW --- WS
    DESP --- WS
    WS --- AV
    SW --- PERM
    SW --- SEG
    SW --- AP
    AP --- WPA2
    AP --- MOV
    OFI --- EQ
    OFI --- TEL
    OFI --- EXP
    EQ --- ENL
    TEL --- ENL
    INET --- ENL

    PORTAL -.- X_WAF
    CORREO -.- X_MFA
    CORREO -.- X_DMARC
    SW -.- X_VLAN
    SW -.- X_SIEM
    NAS -.- X_BK
    AV -.- X_EDR
    WPA2 -.- X_GUEST
    ENL -.- X_VPN
    ENL -.- X_UPS

    SEDE ~~~ LEY
    TER ~~~ LEY

    style EXT fill:#EEF3F9,stroke:#A0AEC0
    style SEDE fill:#F6F6F2,stroke:#A0AEC0
    style TER fill:#F7F2EA,stroke:#A0AEC0
    style SRV fill:#FFFFFF,stroke:#A0AEC0
    style ADM fill:#FFFFFF,stroke:#A0AEC0
    style POL fill:#FFFFFF,stroke:#A0AEC0
    style WIFI fill:#FFFFFF,stroke:#A0AEC0
    style LEY fill:#FFFFFF,stroke:#A0AEC0

    classDef publico fill:#E8EEF6,stroke:#4A6FA5,color:#1A202C
    classDef generado fill:#FFFFFF,stroke:#4A5568,color:#1A202C
    classDef externo fill:#FFFFFF,stroke:#2B6CB0,stroke-width:1.5px,color:#1A202C
    classDef existe fill:#FFF1F0,stroke:#C53030,stroke-width:2px,color:#1A202C
    classDef noexiste fill:#F7FAFC,stroke:#718096,stroke-width:1.5px,stroke-dasharray:6 4,color:#4A5568
    classDef nota fill:#FFFFFF,stroke:#A0AEC0,color:#4A5568,font-style:italic

    class CIU,DESP,OFI,EXP,SEG,L1 publico
    class SW,AD,APP,WS,MOV,AP,TEL,L2 generado
    class INET,PORTAL,PLAT,CORREO,BD,PERM,FIRMA,EQ,ENL,L3 externo
    class FW,NAS,AV,WPA2,L4 existe
    class X_WAF,X_MFA,X_DMARC,X_VLAN,X_SIEM,X_BK,X_EDR,X_GUEST,X_VPN,X_UPS,L5 noexiste
    class L6 nota
```

## Leyenda de procedencia

| Marca | Significado |
|---|---|
| 🟢 | **Público verificado:** dato de fuentes oficiales de la Gobernación (ubicación de la sede, áreas del organigrama, oficinas territoriales, personal, servicios y plataformas enlazadas). |
| 🟣 | **Generado:** componente ficticio de la réplica (servidores, red, Wi-Fi, controles y su ausencia), creado porque la infraestructura real no es pública. |
| 🟢🟣 | **Mixto:** activo cuya existencia es pública y cuyo detalle técnico es generado (por ejemplo, el portal web y su alojamiento). |
| Caja con borde rojo continuo y ✓ | Control de seguridad que **existe** en la situación inicial de la réplica. |
| Caja gris con borde discontinuo y ✗ | Control que **NO existe** en la situación inicial; la línea punteada lo une al elemento que queda sin proteger. |

**Modelo académico, no representa la red real.**

## Controles en la situación inicial

| Estado | Control | Elemento | Riesgo relacionado (3.3) |
|---|---|---|---|
| ✓ Existe | Firewall perimetral con UTM | ACT-22 | — |
| ✓ Existe | Antivirus tradicional | ACT-01 | R02, R11 |
| ✓ Existe | WPA2 con clave compartida | ACT-21 | R09 |
| ✓ Existe | Copia diaria en NAS, en la misma red | ACT-06 | R02, R07 |
| ✗ No existe | Segmentación VLAN y listas de control de acceso | ACT-20 | R10 |
| ✗ No existe | Registro centralizado de eventos (SIEM) | ACT-20 | R03 |
| ✗ No existe | EDR con consola central | ACT-01, ACT-02 | R02, R11 |
| ✗ No existe | Copia externa y pruebas de restauración | ACT-06 | R07 |
| ✗ No existe | MFA en correo y accesos remotos | ACT-25, ACT-12 | R01 |
| ✗ No existe | SPF, DKIM y DMARC | ACT-25 | R06 |
| ✗ No existe | Firewall de aplicaciones web | ACT-09 | R08 |
| ✗ No existe | Red de invitados aislada | ACT-21 | R09 |
| ✗ No existe | VPN entre la sede y el territorio | ACT-23 | — |
| ✗ No existe | UPS y enlace de respaldo en territorio | ACT-23 | R12 |

Los controles ausentes son supuestos de la réplica 🟣 (registro G14 a G25). No provienen de pruebas sobre los sistemas reales, sobre los que no se ejecutó ninguna acción técnica. Las medidas para cubrirlos se proponen en las secciones 2.3 y 3.3 y se dibujan en `A1.5-diagrama-entorno.png`.
