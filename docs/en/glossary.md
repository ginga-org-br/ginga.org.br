---
title: Ginga & TV 3.0 Glossary
description: Searchable glossary and acronym reference for Ginga middleware (ISDB-Tb / TV 2.5) and Brazilian TV 3.0 (DTV+) standards across RF, IP transport, signaling, media, and applications.
---

# Ginga & TV 3.0 Glossary

Searchable terminology and acronym reference covering the **Ginga** interactive TV middleware (ISDB-Tb / TV 2.5) and the Brazilian **TV 3.0 (DTV+)** broadcast architecture (ABNT NBR 25601–25609:2025).

## Ginga Middleware & Ecosystem

| Acronym | Expansion | Definition & Reference |
| :--- | :--- | :--- |
| **ABNT** | Brazilian Association of Technical Standards (*Associação Brasileira de Normas Técnicas*) | Brazilian national standards body publishing the ABNT NBR 15606 (TV 2.5) and ABNT NBR 25601–25609 (TV 3.0) series ([Standards](standards.md)). |
| **API** | Application Programming Interface | Standardized software interface exposed by receiver subsystems (Ginga-HTML5, NCLua, Ginga-CC-WebServices) to interactive applications. |
| **ARIB** | Association of Radio Industries and Businesses | Japanese standardization organization behind the original ISDB-T terrestrial digital TV standard adapted by Brazil. |
| **ATSC** | Advanced Television Systems Committee | Standards organization behind ATSC 3.0, whose physical, transport, and signaling specifications inform Brazil's TV 3.0 stack ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **DOM** | Document Object Model | Tree-based W3C representation of HTML/XML documents manipulated via JavaScript in [Ginga-HTML5](gingahtml5/index.md). |
| **DTV** | Digital Television | Digital broadcasting systems delivering audio, video, and interactive data over terrestrial, cable, or IP networks. |
| **Ginga-CC** | Ginga Common Core | Shared middleware core coordinating media decoding, tuning, graphics planes, and services across Ginga presentation engines. |
| **Ginga-CC-WebServices** | Ginga Common Core Web Services | REST and WebSocket API specification (ABNT NBR 15606-11) exposing broadcast, receiver, and companion-device capabilities to applications ([Ginga-HTML5](gingahtml5/index.md)). |
| **Ginga-HTML5** | Ginga HTML5 Runtime | Standardized HTML5, CSS, and JavaScript presentation profile (ABNT NBR 15606-10) for interactive TV 2.5 and TV 3.0 applications ([Ginga-HTML5](gingahtml5/index.md)). |
| **Ginga-J** | Ginga Java Procedural Environment | Java DTV procedural execution environment defined in ABNT NBR 15606-4/6 for legacy ISDB-Tb interactive applications. |
| **Ginga-NCL** | Ginga Nested Context Language Runtime | Declarative presentation engine for NCL and NCLua interactive applications (ABNT NBR 15606-2, ITU-T H.761) ([Ginga-NCL](gingancl/index.md)). |
| **ISDB-TB** | Integrated Services Digital Broadcasting - Terrestrial Broadband | Brazilian-Japanese terrestrial digital TV standard (also written ISDB-Tb) adopted across Brazil and South America ([Standards](standards.md)). |
| **ITU-T** | International Telecommunication Union - Telecommunication Standardization Sector | United Nations agency publishing international telecommunications recommendations such as ITU-T H.761 for Ginga-NCL. |
| **LAViD** | Digital Video Applications Laboratory (*Laboratório de Aplicações de Vídeo Digital*) | Research laboratory at UFPB instrumental in the design, standardization, and reference tools of Ginga and TV 3.0. |
| **Lua** | Lightweight Scripting Language | Embeddable scripting language created at PUC-Rio and adopted by NCLua for procedural logic inside NCL documents ([NCLua](gingancl/nclua/index.md)). |
| **NBR** | Brazilian Standard (*Norma Brasileira*) | Official technical standard identifier issued by ABNT ([Standards](standards.md)). |
| **NCL** | Nested Context Language | Modular XML declarative language for spatio-temporal synchronization and interactive multimedia applications ([Ginga-NCL](gingancl/index.md)). |
| **NCL360** | Nested Context Language 360 | Declarative language extending NCL concepts for 360-degree immersive scenes combining 360° video, 2D media, 3D objects, and spatial audio on VR headsets ([NCL360](gingancl/ncl360.md)). |
| **NCLua** | NCL-integrated Lua Scripting Environment | Standardized Lua runtime (`event`, `canvas`, `settings`) embedded inside NCL `<media>` nodes ([NCLua](gingancl/nclua/index.md)). |
| **PUC-Rio** | Pontifical Catholic University of Rio de Janeiro | University where NCL, NCM, Lua, and the Ginga-NCL subsystem were conceived and developed. |
| **SBTVD** | Brazilian Digital Television System (*Sistema Brasileiro de Televisão Digital*) | Brazilian Digital TV Forum and national system governing ISDB-Tb, TV 2.5, and TV 3.0 (DTV+) specifications ([Standards](standards.md)). |
| **SMIL** | Synchronized Multimedia Integration Language | W3C XML multimedia timing language whose transition taxonomy is referenced by NCL `<transition>` elements. |
| **UFPB** | Federal University of Paraíba | Brazilian university home to LAViD and core contributor to Ginga-J, Ginga-CC, and TV 3.0 architectures. |

## TV 3.0 Physical Layer & RF

| Acronym | Expansion | Definition & Reference |
| :--- | :--- | :--- |
| **ALP** | ATSC Link-Layer Protocol | Link-layer encapsulation protocol mapping IP packets and signaling tables onto physical layer frames in [TV 3.0 Architecture](guides/tv3.0-architecture.md). |
| **FEC** | Forward Error Correction | Channel coding (LDPC/BCH) enabling receivers to recover bit errors over noisy RF links without retransmission. |
| **LDM** | Layered Division Multiplexing | Power-domain multiplexing technique combining a robust core layer and an enhanced layer in the same RF channel ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **LMT** | Link Mapping Table | Link-layer table mapping IP multicast sessions to specific Physical Layer Pipes (PLPs) over ALP. |
| **MIMO** | Multiple-Input Multiple-Output | Multi-antenna transmission and reception technique (2x2 cross-polarized in TV 3.0) that increases channel capacity and robustness. |
| **OFDM** | Orthogonal Frequency-Division Multiplexing | Multi-carrier modulation scheme resilient to multipath interference in terrestrial broadcasting. |
| **OTA** | Over-the-Air | Terrestrial radio-frequency broadcast delivery directly from transmission towers to receiver antennas. |
| **PLP** | Physical Layer Pipe | Configurable logical data channel inside an RF broadcast frame with independent modulation and FEC robustness parameters ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **SFN** | Single-Frequency Network | Broadcast network topology where multiple synchronized transmitters broadcast the same signal on the same RF frequency. |
| **SISO** | Single-Input Single-Output | Conventional single-antenna broadcast transmission and reception configuration. |
| **STLTP** | Studio-to-Transmitter Link Transport Protocol | IP-based transport protocol carrying baseband frames and timing metadata from the broadcast studio to RF exciters ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **TxID** | Transmitter IDentification | Unique RF watermark sequence embedded in the broadcast frame to identify individual transmitters inside an SFN. |

## IP Transport & Media Delivery

| Acronym | Expansion | Definition & Reference |
| :--- | :--- | :--- |
| **ALC** | Asynchronous Layered Coding | Massively scalable IP multicast transport protocol underlying ROUTE for unidirectional broadcast object delivery. |
| **DASH** | Dynamic Adaptive Streaming over HTTP | ISO/IEC 23009-1 adaptive streaming standard used across both broadband and broadcast (ROUTE/DASH) delivery in [TV 3.0 Architecture](guides/tv3.0-architecture.md). |
| **HLS** | HTTP Live Streaming | Adaptive HTTP media streaming protocol used in broadband OTT workflows. |
| **IPTV** | Internet Protocol Television | Managed IP network television delivery; ITU-T H.761 standardizes Ginga-NCL for IPTV services. |
| **ISOBMFF** | ISO Base Media File Format | Container format (ISO/IEC 14496-12, CMAF/MP4 segments) carrying TV 3.0 audio, video, and subtitle tracks. |
| **LCT** | Layered Coding Transport | Building-block header format used by ALC and ROUTE to identify transport sessions and object boundaries. |
| **MMT** | MPEG Media Transport | IP-based media transport specification (ISO/IEC 23008-1) alternative to ROUTE/DASH in broadcast ecosystems. |
| **MMTP** | MPEG Media Transport Protocol | Application-layer packet protocol carrying MMT media processing units over UDP/IP. |
| **MPD** | Media Presentation Description | XML manifest describing DASH periods, adaptation sets, representations, and segment timing ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **NRT** | Non-Real Time | Broadcast delivery of files, application packages, or cached media assets not bound to live linear playback. |
| **OTT** | Over-the-Top | Broadband internet media and application delivery operating independently of broadcast or managed IPTV networks. |
| **PCAP** | Packet Capture | Standard network packet capture format used for inspecting and replaying TV 3.0 IP/ROUTE/LLS streams. |
| **ROUTE** | Real-time Object delivery over Unidirectional Transport | Primary TV 3.0 broadcast IP transport protocol delivering DASH segments, SLS signaling, and NRT application files over UDP/IP ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **TOI** | Transport Object Identifier | Unique numeric identifier inside an LCT/ROUTE packet header identifying a specific file or media segment in a transport session. |
| **VoD** | Video on Demand | Interactive on-demand video playback delivered over broadband return channels or cached NRT storage. |

## Signaling, Guides & App Packaging

| Acronym | Expansion | Definition & Reference |
| :--- | :--- | :--- |
| **APD** | Associated Procedure Description | Metadata descriptor specifying how a receiver fetches or executes associated broadband/broadcast procedures. |
| **BALD** | Broadcaster Application Location Description | TV 3.0 signaling document locating broadcaster application entry points and resources ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **BAM** | Bootstrap Application Manifest | Manifest describing bootstrap application packages, resources, and integrity metadata delivered to TV 3.0 receivers. |
| **BAMT** | Bootstrap Application Manifest Table | Low-level signaling table referencing bootstrap broadcaster applications for immediate TV 3.0 app-first startup ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **CDT** | Certification Data Table | Signaling table distributing digital certificates and trust anchors used to verify signed broadcast signaling and applications. |
| **DWD** | Distribution Window Description | Signaling metadata defining time windows during which broadcast or broadband content distributions are active. |
| **ECG** | Electronic Content Guide | Rich interactive program and on-demand content catalog presented by TV 3.0 broadcaster applications. |
| **EPG** | Electronic Programming Guide | Traditional schedule guide listing linear television programs and broadcast times. |
| **ESG** | Electronic Service Guide | Standardized IP-delivered metadata service describing available broadcast and broadband TV 3.0 services and schedules ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **HELD** | HTML Entry pages Location Description | SLS XML document identifying HTML5/Ginga broadcaster application entry URLs and lifecycle triggers. |
| **LLS** | Low-Level Signaling | Fast-acquisition UDP/IP signaling tables (such as SLT, BAMT, RRT, AEAT, CDT, RSAT, TBSAT) enabling rapid channel scan and service bootstrap ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **RRT** | Rating Region Table | Low-level signaling table defining regional parental advisory and content rating dimensions. |
| **RSAT** | Regional Service Availability Table | LLS table declaring geographic/regional availability of broadcast services across transmitter coverage areas. |
| **S-TSID** | Service-based Transport Session Instance Description | SLS XML document mapping a service's media and application files onto specific ROUTE LCT transport sessions. |
| **SGDD** | Service Guide Delivery Descriptor | Descriptor announcing available ESG delivery units and update versions over ROUTE. |
| **SGDU** | Service Guide Delivery Unit | Packaged ESG metadata payload containing service, schedule, and content fragments. |
| **SLS** | Service Layer Signaling | Per-service XML metadata bundle (USBD, S-TSID, MPD, HELD, BALD) delivered via ROUTE to acquire media and applications ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **SLT** | Service List Table | Core LLS bootstrap table enumerating all broadcast services and their SLS IP multicast endpoints. |
| **TBSAT** | Transmitter's Best Server Area Table | LLS table aiding receivers in selecting the optimal transmitter and regional broadcast service in multi-transmitter deployments. |
| **USBD** | User Service Bundle Description | SLS root XML document linking a broadcast service to its S-TSID, MPD, and interactive application signaling. |

## Video, Audio, Captions & DRM

| Acronym | Expansion | Definition & Reference |
| :--- | :--- | :--- |
| **AVC** | Advanced Video Coding | H.264 video compression standard (ISO/IEC 14496-10) used in ISDB-Tb / TV 2.5 broadcasting and broadband fallback. |
| **CENC** | Common Encryption | ISO/IEC 23001-7 standard allowing a single encrypted ISOBMFF media stream to be decrypted by multiple DRM systems. |
| **EME** | Encrypted Media Extensions | W3C browser API enabling protected media decryption inside HTML5 `<video>` / `<audio>` elements ([Ginga-HTML5](gingahtml5/index.md)). |
| **HDR** | High Dynamic Range | Extended luminance and color volume video format (PQ / HLG) supported in TV 3.0 video profiles. |
| **HEVC** | High Efficiency Video Coding | H.265 video codec (ISO/IEC 23008-2) delivering improved compression over AVC for UHD/HDR broadcasts. |
| **HLG** | Hybrid Log-Gamma | Backward-compatible HDR transfer function (ITU-R BT.2100) suited for live terrestrial television broadcasting. |
| **IMSC1** | Internet Media Subtitles and Captions 1 | W3C TTML profile standardized for closed captions and subtitles in TV 3.0 IP/DASH streams ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **LCEVC** | Low Complexity Enhancement Video Coding | MPEG-5 Part 2 enhancement layer codec (ISO/IEC 23094-2) paired with base codecs (such as VVC) in Brazil's TV 3.0 video architecture. |
| **V3C** | Visual Volumetric Video-based Coding | ISO/IEC 23090-5 framework for volumetric and immersive visual media compression. |
| **VVC** | Versatile Video Coding | H.266 next-generation video codec (ISO/IEC 23090-3) selected as the primary video coding standard for Brazilian TV 3.0 ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **WebVTT** | Web Video Text Tracks | W3C text-based caption and subtitle format supported in HTML5 `<track>` elements. |

## Application Platform, Receivers, Alerting & Privacy

| Acronym | Expansion | Definition & Reference |
| :--- | :--- | :--- |
| **AEA** | Advanced Emergency informAtion | Rich multimedia emergency alerting framework for TV 3.0 receivers ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **AEA-MF** | Advanced Emergency informAtion Message Format | Structured message format carrying rich text, audio, maps, and instructions for AEA alerts. |
| **AEAT** | Advanced Emergency informAtion Table | LLS table transporting active emergency alerts directly to receivers for immediate wakeup and presentation. |
| **AoP** | Application-oriented Platform | TV 3.0 receiver software layer running standardized broadcaster applications (DTV+ / Ginga) in an app-first paradigm ([TV 3.0 Architecture](guides/tv3.0-architecture.md)). |
| **BDR** | Built-in Display Receiver | Integrated television set containing a native TV tuner and display panel. |
| **CAP** | Common Alerting Protocol | OASIS XML standard for exchanging public warnings and emergency alerts across civil defense agencies and broadcast headends. |
| **GTW** | Gateway | Home receiver device that tunes terrestrial RF signals and distributes IP broadcast streams to connected screens over LAN/Wi-Fi. |
| **LGPD** | Brazilian General Data Protection Law (*Lei Geral de Proteção de Dados Pessoais*) | Brazilian federal privacy legislation (Law No. 13.709/2018) governing viewer consent and personal data handling in interactive TV and portals. |
| **OSN** | OnscreenMessageNotification | Receiver notification interface displaying emergency or system messages over active television playback. |
| **PRP** | Proprietary Receiver Platform | Manufacturer-specific smart TV operating system layer coexisting with the standardized AoP. |
| **PRRD** | Privacy Record Request Description | TV 3.0 privacy metadata descriptor allowing applications to declare and request viewer data permissions transparently under LGPD. |
| **RP** | Receiver Platform (AoP + PRP) | Complete TV 3.0 receiver software architecture combining the standardized Application-oriented Platform and the Proprietary Receiver Platform. |
| **STB** | Set-top Box | External digital TV converter/receiver unit connected to a television display via HDMI. |
