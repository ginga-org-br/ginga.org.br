---
title: Glosario de Ginga y TV 3.0
description: Glosario buscable y referencia de siglas del middleware Ginga (ISDB-Tb / TV 2.5) y de la TV 3.0 brasileña (DTV+), abarcando RF, transporte IP, señalización, medios y aplicaciones.
---

# Glosario de Ginga y TV 3.0

Referencia buscable de terminología y siglas del middleware interactivo **Ginga** (ISDB-Tb / TV 2.5) y la arquitectura brasileña de **TV 3.0 (DTV+)** según las normas ABNT NBR 25601–25609:2025.

## Middleware Ginga y Ecosistema

| Sigla | Expansión | Definición y Referencia |
| :--- | :--- | :--- |
| **ABNT** | Asociación Brasileña de Normas Técnicas (*Associação Brasileira de Normas Técnicas*) | Organismo nacional brasileño de normalización que publica las series ABNT NBR 15606 (TV 2.5) y ABNT NBR 25601–25609 (TV 3.0) ([Normas](standards.md)). |
| **API** | *Application Programming Interface* | Interfaz de programación estandarizada expuesta por los subsistemas del receptor (Ginga-HTML5, NCLua, Ginga-CC-WebServices) a las aplicaciones interactivas. |
| **ARIB** | *Association of Radio Industries and Businesses* | Organización japonesa de estandarización creadora del estándar ISDB-T adaptado por Brasil. |
| **ATSC** | *Advanced Television Systems Committee* | Organización detrás de ATSC 3.0, cuyas especificaciones de capa física, transporte y señalización fundamentan la pila de TV 3.0 ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **DOM** | *Document Object Model* | Representación en árbol del W3C para documentos HTML/XML manipulados mediante JavaScript en [Ginga-HTML5](gingahtml5/index.md). |
| **DTV** | *Digital Television* | Sistemas de televisión digital que transmiten audio, video y datos interactivos por radiodifusión terrestre, cable o redes IP. |
| **Ginga-CC** | *Ginga Common Core* | Núcleo común del middleware que coordina la decodificación de medios, la sintonía, los planos gráficos y los servicios entre los motores de presentación Ginga. |
| **Ginga-CC-WebServices** | Servicios Web de Ginga Common Core | Especificación de APIs REST y WebSocket (ABNT NBR 15606-11) que expone capacidades de radiodifusión, receptor y dispositivos secundarios a las aplicaciones ([Ginga-HTML5](gingahtml5/index.md)). |
| **Ginga-HTML5** | Entorno de Ejecución Ginga para Aplicaciones HTML5 | Perfil estandarizado de HTML5, CSS y JavaScript (ABNT NBR 15606-10) para aplicaciones interactivas de TV 2.5 y TV 3.0 ([Ginga-HTML5](gingahtml5/index.md)). |
| **Ginga-J** | Entorno Procedimental Ginga para Aplicaciones Java | Entorno de ejecución Java DTV definido en ABNT NBR 15606-4/6 para aplicaciones interactivas heredadas de ISDB-Tb. |
| **Ginga-NCL** | Entorno Declarativo Ginga para Aplicaciones NCL | Motor de presentación declarativa para documentos NCL y scripts NCLua (ABNT NBR 15606-2, UIT-T H.761) ([Ginga-NCL](gingancl/index.md)). |
| **ISDB-TB** | *Integrated Services Digital Broadcasting - Terrestrial Broadband* | Estándar japonés-brasileño de televisión digital terrestre (también escrito ISDB-Tb) adoptado en Brasil y América del Sur ([Normas](standards.md)). |
| **ITU-T** | *International Telecommunication Union - Telecommunication Standardization Sector* | Sector de normalización de la UIT que publica recomendaciones internacionales como UIT-T H.761 para Ginga-NCL. |
| **LAViD** | Laboratorio de Aplicaciones de Video Digital (*Laboratório de Aplicações de Vídeo Digital*) | Laboratorio de investigación de la UFPB fundamental en el diseño, la estandarización y las herramientas de referencia de Ginga y TV 3.0. |
| **Lua** | Lenguaje de Script Liviano | Lenguaje de script embebible creado en la PUC-Rio y adoptado por NCLua para lógica procedimental en documentos NCL ([NCLua](gingancl/nclua/index.md)). |
| **NBR** | Norma Brasileña (*Norma Brasileira*) | Identificador oficial de norma técnica publicada por la ABNT ([Normas](standards.md)). |
| **NCL** | *Nested Context Language* | Lenguaje declarativo modular basado en XML para sincronización espacio-temporal y aplicaciones multimedia interactivas ([Ginga-NCL](gingancl/index.md)). |
| **NCL360** | *Nested Context Language 360* | Lenguaje declarativo que extiende los conceptos de NCL para escenas inmersivas de 360° combinando video 360°, medios 2D, objetos 3D y audio espacial en visores de RV ([NCL360](gingancl/ncl360.md)). |
| **NCLua** | Entorno de Script Lua Integrado en NCL | Entorno estandarizado en Lua (`event`, `canvas`, `settings`) integrado en nodos `<media>` de NCL ([NCLua](gingancl/nclua/index.md)). |
| **PUC-Rio** | Pontificia Universidad Católica de Río de Janeiro | Universidad donde se concibieron y desarrollaron NCL, NCM, Lua y el subsistema Ginga-NCL. |
| **SBTVD** | Sistema Brasileño de Televisión Digital (*Sistema Brasileiro de Televisão Digital*) | Foro y sistema nacional que rige las especificaciones técnicas de ISDB-Tb, TV 2.5 y TV 3.0 (DTV+) ([Normas](standards.md)). |
| **SMIL** | *Synchronized Multimedia Integration Language* | Lenguaje XML del W3C para sincronización multimedia cuya taxonomía de transiciones es referenciada por los elementos `<transition>` de NCL. |
| **UFPB** | Universidad Federal de Paraíba | Universidad brasileña sede del LAViD y contribuyente clave a Ginga-J, Ginga-CC y la arquitectura de TV 3.0. |

## Capa Física y RF de la TV 3.0

| Sigla | Expansión | Definición y Referencia |
| :--- | :--- | :--- |
| **ALP** | *ATSC Link-Layer Protocol* | Protocolo de capa de enlace que encapsula paquetes IP y tablas de señalización sobre tramas de capa física en la [Arquitectura de la TV 3.0](guides/tv3.0-architecture.md). |
| **FEC** | *Forward Error Correction* | Codificación de corrección de errores hacia adelante (LDPC/BCH) que permite recuperar errores de bit sobre enlaces de RF sin retransmisión. |
| **LDM** | *Layered Division Multiplexing* | Técnica de multiplexación por división de potencia que combina una capa núcleo robusta y una capa mejorada en el mismo canal de RF ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **LMT** | *Link Mapping Table* | Tabla de capa de enlace que asigna sesiones IP multicast a *Physical Layer Pipes* (PLPs) específicos sobre ALP. |
| **MIMO** | *Multiple-Input Multiple-Output* | Técnica de transmisión y recepción multiantena (2x2 con polarización cruzada en TV 3.0) que incrementa capacidad y robustez del canal. |
| **OFDM** | *Orthogonal Frequency-Division Multiplexing* | Esquema de modulación multiportadora resistente a la interferencia multitrayecto en radiodifusión terrestre. |
| **OTA** | *Over-the-Air* | Entrega directa por radiodifusión terrestre en radiofrecuencia desde torres transmisoras hasta antenas receptoras. |
| **PLP** | *Physical Layer Pipe* | Canal lógico configurable dentro de una trama de RF con parámetros independientes de modulación y robustez FEC ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **SFN** | *Single-Frequency Network* | Topología de red de frecuencia única donde múltiples transmisores sincronizados emiten la misma señal en la misma frecuencia RF. |
| **SISO** | *Single-Input Single-Output* | Configuración convencional de transmisión y recepción con una sola antena. |
| **STLTP** | *Studio-to-Transmitter Link Transport Protocol* | Protocolo de transporte sobre IP que lleva tramas de banda base y temporización desde el estudio hasta los transmisores de RF ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **TxID** | *Transmitter IDentification* | Secuencia única de identificación en la trama de RF para identificar transmisores individuales dentro de una red SFN. |

## Transporte IP y Entrega de Medios

| Sigla | Expansión | Definición y Referencia |
| :--- | :--- | :--- |
| **ALC** | *Asynchronous Layered Coding* | Protocolo multicast IP masivamente escalable que sustenta a ROUTE para la entrega unidireccional de objetos en radiodifusión. |
| **DASH** | *Dynamic Adaptive Streaming over HTTP* | Estándar de streaming adaptativo (ISO/IEC 23009-1) usado tanto en banda ancha como en radiodifusión (ROUTE/DASH) en la [Arquitectura de la TV 3.0](guides/tv3.0-architecture.md). |
| **HLS** | *HTTP Live Streaming* | Protocolo de streaming adaptativo sobre HTTP utilizado en flujos OTT por banda ancha. |
| **IPTV** | *Internet Protocol Television* | Entrega de televisión sobre redes IP gestionadas; la recomendación UIT-T H.761 estandariza Ginga-NCL para IPTV. |
| **ISOBMFF** | *ISO Base Media File Format* | Formato contenedor (ISO/IEC 14496-12, segmentos CMAF/MP4) que transporta pistas de video, audio y subtítulos en TV 3.0. |
| **LCT** | *Layered Coding Transport* | Formato de cabecera modular usado por ALC y ROUTE para identificar sesiones de transporte y límites de objetos. |
| **MMT** | *MPEG Media Transport* | Especificación de transporte multimedia sobre IP (ISO/IEC 23008-1) alternativa a ROUTE/DASH en ecosistemas de radiodifusión. |
| **MMTP** | *MPEG Media Transport Protocol* | Protocolo de paquetes de capa de aplicación que transporta unidades MMT sobre UDP/IP. |
| **MPD** | *Media Presentation Description* | Manifiesto XML que describe períodos, conjuntos de adaptación, representaciones y temporización de segmentos DASH ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **NRT** | *Non-Real Time* | Entrega por radiodifusión de archivos, paquetes de aplicaciones o medios en caché fuera de la reproducción lineal en tiempo real. |
| **OTT** | *Over-the-Top* | Distribución de medios y aplicaciones por banda ancha de forma independiente de la radiodifusión o redes IPTV gestionadas. |
| **PCAP** | *Packet Capture* | Formato estándar de captura de paquetes de red empleado para inspeccionar y reproducir flujos IP/ROUTE/LLS de TV 3.0. |
| **ROUTE** | *Real-time Object delivery over Unidirectional Transport* | Protocolo principal de transporte IP de radiodifusión en TV 3.0 que entrega segmentos DASH, señalización SLS y archivos NRT sobre UDP/IP ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **TOI** | *Transport Object Identifier* | Identificador numérico único dentro de la cabecera LCT/ROUTE que distingue cada archivo o segmento de medios en una sesión de transporte. |
| **VoD** | *Video on Demand* | Reproducción interactiva de video bajo demanda a través del canal de retorno de banda ancha o almacenamiento NRT local. |

## Señalización, Guías y Empaquetado de Aplicaciones

| Sigla | Expansión | Definición y Referencia |
| :--- | :--- | :--- |
| **APD** | *Associated Procedure Description* | Descriptor de metadatos que indica cómo un receptor obtiene o ejecuta procedimientos asociados de banda ancha o radiodifusión. |
| **BALD** | *Broadcaster Application Location Description* | Documento de señalización de TV 3.0 que localiza los puntos de entrada y recursos de las aplicaciones de las emisoras ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **BAM** | *Bootstrap Application Manifest* | Manifiesto que describe paquetes de aplicaciones de arranque (*bootstrap*), recursos y metadatos de integridad entregados a receptores TV 3.0. |
| **BAMT** | *Bootstrap Application Manifest Table* | Tabla de señalización de bajo nivel que referencia las aplicaciones de arranque de emisoras para inicio rápido orientado a aplicaciones en TV 3.0 ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **CDT** | *Certification Data Table* | Tabla de señalización que distribuye certificados digitales y anclas de confianza para verificar señalizaciones y aplicaciones firmadas. |
| **DWD** | *Distribution Window Description* | Metadato de señalización que define ventanas temporales en las que las distribuciones de contenido por radiodifusión o banda ancha están activas. |
| **ECG** | *Electronic Content Guide* | Catálogo interactivo de programación lineal y contenido bajo demanda presentado por las aplicaciones de emisoras en TV 3.0. |
| **EPG** | *Electronic Programming Guide* | Guía electrónica tradicional que lista la programación y horarios de la televisión lineal. |
| **ESG** | *Electronic Service Guide* | Servicio estandarizado de metadados sobre IP que describe los servicios y horarios de radiodifusión y banda ancha en TV 3.0 ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **HELD** | *HTML Entry pages Location Description* | Documento XML de SLS que identifica las URL de entrada y disparadores de ciclo de vida de aplicaciones HTML5/Ginga. |
| **LLS** | *Low-Level Signaling* | Tablas de señalización rápida sobre UDP/IP (como SLT, BAMT, RRT, AEAT, CDT, RSAT y TBSAT) que permiten sintonía ágil y arranque de servicios ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **RRT** | *Rating Region Table* | Tabla LLS que define dimensiones regionales de clasificación por edades y control parental. |
| **RSAT** | *Regional Service Availability Table* | Tabla LLS que declara la disponibilidad geográfica/regional de los servicios de radiodifusión en las áreas de cobertura de transmisores. |
| **S-TSID** | *Service-based Transport Session Instance Description* | Documento XML de SLS que asigna archivos de medios y aplicaciones de un servicio a sesiones de transporte LCT/ROUTE específicas. |
| **SGDD** | *Service Guide Delivery Descriptor* | Descriptor que anuncia las unidades de entrega ESG disponibles y sus versiones actualizadas a través de ROUTE. |
| **SGDU** | *Service Guide Delivery Unit* | Unidad empaquetada de metadatos ESG con fragmentos de servicios, programación y contenido. |
| **SLS** | *Service Layer Signaling* | Conjunto de metadatos XML por servicio (USBD, S-TSID, MPD, HELD, BALD) entregado por ROUTE para adquirir medios y aplicaciones ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **SLT** | *Service List Table* | Tabla LLS principal que enumera todos los servicios de radiodifusión y sus direcciones IP multicast de SLS. |
| **TBSAT** | *Transmitter's Best Server Area Table* | Tabla LLS que ayuda al receptor a seleccionar el transmisor óptimo y el servicio regional adecuado en despliegues multitransmisor. |
| **USBD** | *User Service Bundle Description* | Documento XML raíz de SLS que vincula un servicio de radiodifusión con su S-TSID, MPD y señalización de aplicaciones interactivas. |

## Video, Audio, Subtítulos y DRM

| Sigla | Expansión | Definición y Referencia |
| :--- | :--- | :--- |
| **AVC** | *Advanced Video Coding* | Estándar de compresión de video H.264 (ISO/IEC 14496-10) usado en radiodifusión ISDB-Tb / TV 2.5 y respaldo de banda ancha. |
| **CENC** | *Common Encryption* | Estándar ISO/IEC 23001-7 que permite descifrar un mismo flujo ISOBMFF cifrado mediante múltiples sistemas DRM. |
| **EME** | *Encrypted Media Extensions* | API del W3C que habilita la reproducción de contenido cifrado en elementos HTML5 `<video>` y `<audio>` ([Ginga-HTML5](gingahtml5/index.md)). |
| **HDR** | *High Dynamic Range* | Formato de video de alto rango dinámico de luminancia y volumen de color (PQ / HLG) soportado en los perfiles de TV 3.0. |
| **HEVC** | *High Efficiency Video Coding* | Códec de video H.265 (ISO/IEC 23008-2) con mayor eficiencia de compresión que AVC para emisiones UHD/HDR. |
| **HLG** | *Hybrid Log-Gamma* | Función de transferencia HDR retrocompatible (UIT-R BT.2100) adecuada para radiodifusión terrestre en vivo. |
| **IMSC1** | *Internet Media Subtitles and Captions 1* | Perfil TTML del W3C estandarizado para subtítulos y *closed captions* en flujos IP/DASH de TV 3.0 ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **LCEVC** | *Low Complexity Enhancement Video Coding* | Códec de capa de mejora MPEG-5 Parte 2 (ISO/IEC 23094-2) combinado con códecs base (como VVC) en la arquitectura de video de TV 3.0 brasileña. |
| **V3C** | *Visual Volumetric Video-based Coding* | Marco ISO/IEC 23090-5 para compresión de medios visuales volumétricos e inmersivos. |
| **VVC** | *Versatile Video Coding* | Códec de video de nueva generación H.266 (ISO/IEC 23090-3) seleccionado como estándar principal de codificación de video de la TV 3.0 brasileña ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **WebVTT** | *Web Video Text Tracks* | Formato textual del W3C para subtítulos soportado en elementos HTML5 `<track>`. |

## Plataforma de Aplicaciones, Receptores, Alertas y Privacidad

| Sigla | Expansión | Definición y Referencia |
| :--- | :--- | :--- |
| **AEA** | *Advanced Emergency informAtion* | Marco de alertas de emergencia multimedia avanzadas para receptores TV 3.0 ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **AEA-MF** | *Advanced Emergency informAtion Message Format* | Formato estructurado de mensajes con texto enriquecido, audio, mapas e instrucciones para alertas AEA. |
| **AEAT** | *Advanced Emergency informAtion Table* | Tabla LLS que transporta alertas de emergencia activas directamente a los receptores para activación y presentación inmediata. |
| **AoP** | *Application-oriented Platform* | Capa de software del receptor TV 3.0 que ejecuta aplicaciones estandarizadas de emisoras (DTV+ / Ginga) bajo un modelo orientado a aplicaciones ([Arquitectura de la TV 3.0](guides/tv3.0-architecture.md)). |
| **BDR** | *Built-in Display Receiver* | Televisor integrado con sintonizador de TV digital y pantalla incorporados. |
| **CAP** | *Common Alerting Protocol* | Estándar XML de OASIS para intercambiar avisos públicos y alertas de emergencia entre defensa civil y cabeceras de transmisión. |
| **GTW** | *Gateway* | Dispositivo receptor doméstico que sintoniza señales terrestres de RF y redistribuye flujos IP a pantallas conectadas por LAN/Wi-Fi. |
| **LGPD** | Ley General de Protección de Datos Personales (*Lei Geral de Proteção de Dados Pessoais*) | Legislación federal brasileña (Ley n.º 13.709/2018) que regula el consentimiento del espectador y el tratamiento de datos personales en TV interactiva y portales web. |
| **OSN** | *OnscreenMessageNotification* | Interfaz de notificación del receptor para mostrar mensajes de emergencia o del sistema sobre la reproducción activa. |
| **PRP** | *Proprietary Receiver Platform* | Capa propietaria del sistema operativo del fabricante del Smart TV que coexiste con la AoP estandarizada. |
| **PRRD** | *Privacy Record Request Description* | Descriptor de metadatos de privacidad de TV 3.0 que permite a las aplicaciones declarar y solicitar permisos de datos de forma transparente bajo la LGPD. |
| **RP** | *Receiver Platform (AoP + PRP)* | Arquitectura completa de software del receptor TV 3.0 que combina la *Application-oriented Platform* estandarizada y la *Proprietary Receiver Platform*. |
| **STB** | *Set-top Box* | Receptor/conversor externo de televisión digital conectado a un televisor mediante HDMI. |
