---
title: "Normas"
description: Catálogo completo de normas ABNT NBR (series 15606 y 25601-25609) y recomendaciones UIT-T para el middleware Ginga, TV 2.5 y TV 3.0 (DTV+).
---

# Normas

## Normas SBTVD

### TV 3.0 {#tv-30}

El [Foro del Sistema Brasileño de TV Digital Terrestre](http://www.forumsbtvd.org.br) coordinó junto a ABNT la elaboración de las normas de la TV 3.0 (conocida comercialmente como DTV+), disponibles en la colección oficial de [ABNT Catálogo](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH).

El conjunto normativo reúne diez documentos publicados en 2025: las nueve normas de la serie ABNT NBR 25601–25609 y la ABNT NBR 15606-11, que especifica los WebServices de Ginga Common Core. La NBR 25609 no aparece aislada en el diagrama de capas porque atraviesa todas ellas. Para una guía visual interactiva de cómo operan en conjunto estas capas, consulte [Arquitectura de la TV 3.0](guides/tv3.0-architecture.md).

| ABNT NBR | Tema | Alcance | Catálogo ABNT |
| :--- | :--- | :--- | :---: |
| **25601** | Capa física OTA | Cumple con ATSC A/322. MIMO y LDM para eficiencia espectral y energética, TxID para segmentación geográfica. VHF o UHF de 44 MHz a 960 MHz, canales de 6, 7 u 8 MHz | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25602** | Capa de transporte | ROUTE/DASH de A/331. Añade BAMT y TBSAT a la LLS, sustituye HELD por BALD en la SLS | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25603** | Codificación de video | VVC, HEVC, AVC y LCEVC; HDR10, SL-HDR1, SL-HDR2, HLG y SMPTE ST 2094-10 y 2094-40; V3C para video volumétrico | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25604** | Codificación de audio | MPEG-H Audio como referencia; AAC, AC-4 y E-AC-3 JOC también decodificados | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25605** | Subtítulos | IMSC1 y WebVTT | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25606** | Lengua de señas | Flujo de video de Libras, flujo de glosa y flujo de movimiento | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25607** | Alerta de emergencia | Sistema AEA: mensajes AEA-MF transportados en la AEAT dentro de la LLS | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25608** | Codificación de aplicaciones | AoP, Ginga-NCL y Ginga-HTML5, WebServices, Application Catalog, Persistent Media Player, Access Panel, BALD, PRRD | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25609** | Receptores | BDR, STB y GTW; nueve perfiles de 4K@60fps a 8K@60fps; recepción de RF | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **15606-11** | TV 3.0 WebServices | Ginga Common Core WebServices — la especificación de API que referencia el Anexo C de la 25608 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549369) |

El conjunto ABNT NBR 25601–25609:2025 se apoya normativamente en:

- **ATSC**: A/321, A/322, A/324, A/330, A/331, A/332 y A/360
- **ISO/IEC**: 23009-1 (MPEG-DASH)
- **IETF**: RFC 8216 (HLS) y RFC 1952 (GZIP)
- **ITU-T**: X.1303 bis (Common Alerting Protocol — CAP)

### TV 2.5 {#tv-25}

El [Foro del Sistema Brasileño de TV Digital Terrestre](http://www.forumsbtvd.org.br) publicó junto a ABNT la serie de normas para el sistema de TV Digital. El Foro SBTVD organiza las normas en una tabla disponible [aquí](https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/espanol/). La siguiente tabla reúne los documentos de Codificación de Datos y Especificación de Transmisión (Capa de Codificación de Aplicaciones) de la TV 2.5.

| Título | ABNT NBR | Portugués | Inglés | Español |
| :--- | :---: | :---: | :---: | :---: |
| **Parte 1: Especificación de codificación de datos** | 15606-1 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535478) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=582299) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=580174) |
| **Parte 2: Ginga-NCL para receptores fijos y móviles – Lenguaje de aplicación XML para codificación de aplicaciones** | 15606-2 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535480) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547251) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=579062) |
| **Parte 3: Especificación de transmisión de datos** | 15606-3 | [2021](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=463784) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=579059) | [2018](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=579057) |
| **Parte 4: Ginga-J: Entorno para la ejecución de aplicaciones procedimentales** | 15606-4 | [2016 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465978) | [2016 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539913) | [2016 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=539911) |
| **Parte 5: Ginga-NCL para receptores portátiles – Lenguaje de aplicación XML para codificación de aplicaciones** | 15606-5 | [2011 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465980) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539917) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=539915) |
| **Parte 6: Java DTV 1.3** | 15606-6 | [2010 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465982) | [2010 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539919) | 2010 |
| **Parte 7: Ginga-NCL – Guía operativa para ABNT NBR 15606-2 y ABNT NBR 15606-5** | 15606-7 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535482) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547253) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549364) |
| **Parte 8: Ginga-J – Guía operativa para ABNT NBR 15606-4** | 15606-8 | [2011 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465984) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539921) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=539923) |
| **Parte 9: Guía operativa para ABNT NBR 15606-1** | 15606-9 | Cancelado | Cancelado | Cancelado |
| **Parte 10: Ginga-HTML5 – Especificación del perfil Ginga HTML5** | 15606-10 | - | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547255) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549367) |
| **Parte 11: Ginga CC WebServices – Especificación de Ginga Common Core WebServices** | 15606-11 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535486) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547257) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549369) |
| **Parte 12: Ginga CC WebServices – Guía operativa para ABNT NBR 15606-11** | 15606-12 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535488) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547259) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549371) |

## Normas ITU-T

- [ITU-T H.761: Nested context language (NCL) and Ginga-NCL for IPTV services](http://www.itu.int/rec/T-REC-H.761)
