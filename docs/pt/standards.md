---
title: "Normas"
description: Catálogo completo das normas ABNT NBR (séries 15606 e 25601-25609) e recomendações ITU-T para o middleware Ginga, TV 2.5 e TV 3.0 (DTV+).
---

# Normas

## Normas SBTVD

### TV 3.0 {#tv-30}

O [Fórum do Sistema Brasileiro de TV Digital Terrestre](http://www.forumsbtvd.org.br) coordenou junto à ABNT a elaboração das normas da TV 3.0 (conhecida comercialmente como DTV+), disponíveis na coleção oficial do [ABNT Catálogo](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH).

O conjunto normativo reúne dez documentos publicados em 2025: as nove normas da série ABNT NBR 25601–25609 e a ABNT NBR 15606-11, que especifica o Ginga Common Core dos WebServices. A NBR 25609 não aparece isolada no diagrama de camadas porque atravessa todas elas. Para um guia visual interativo de como essas camadas operam em conjunto, consulte [Arquitetura da TV 3.0](guides/tv3.0-architecture.md).

| ABNT NBR | Tema | O que entrega | Catálogo ABNT |
| :--- | :--- | :--- | :---: |
| **25601** | Camada física OTA | Cumpre a ATSC A/322. MIMO e LDM para eficiência espectral e energética, TxID para segmentação geográfica. VHF ou UHF de 44 MHz a 960 MHz, canais de 6, 7 ou 8 MHz | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25602** | Camada de transporte | ROUTE/DASH da A/331. Acrescenta BAMT e TBSAT à LLS, substitui a HELD pela BALD na SLS | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25603** | Codificação de vídeo | VVC, HEVC, AVC e LCEVC; HDR10, SL-HDR1, SL-HDR2, HLG e SMPTE ST 2094-10 e 2094-40; V3C para volumétrico | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25604** | Codificação de áudio | MPEG-H Audio como referência; AAC, AC-4 e E-AC-3 JOC também decodificados | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25605** | Legendas | IMSC1 e WebVTT | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25606** | Língua de sinais | Stream de vídeo de Libras, stream de gloss e stream de movimento | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25607** | Alerta de emergência | Sistema AEA: mensagens AEA-MF transportadas na AEAT dentro da LLS | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25608** | Codificação de aplicações | AoP, Ginga-NCL e Ginga-HTML5, WebServices, Application Catalog, Persistent Media Player, Access Panel, BALD, PRRD | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **25609** | Receptores | BDR, STB e GTW; nove perfis de 4K@60fps a 8K@60fps; recepção de RF | [2025](https://www.abntcatalogo.com.br/pnm.aspx?Q=T3R6TlNsWGtvZkJKUlhNR2s4YjdyWEdSNU9JVllRM2RWaXBtZlpuNUlzYz0=#showH) |
| **15606-11** | TV 3.0 WebServices | Ginga Common Core WebServices — a especificação da API que o Anexo C da 25608 referencia | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535486) |

O conjunto ABNT NBR 25601–25609:2025 se apoia normativamente em:

- **ATSC**: A/321, A/322, A/324, A/330, A/331, A/332 e A/360
- **ISO/IEC**: 23009-1 (MPEG-DASH)
- **IETF**: RFC 8216 (HLS) e RFC 1952 (GZIP)
- **ITU-T**: X.1303 bis (Common Alerting Protocol — CAP)

### TV 2.5 {#tv-25}

O [Fórum do Sistema Brasileiro de TV Digital Terrestre](http://www.forumsbtvd.org.br) publicou junto à ABNT a série de normas para o sistema de TV Digital. O Fórum SBTVD organiza as normas em uma tabela disponível [aqui](https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/portugues/). A tabela abaixo reúne os documentos de Codificação de Dados e Especificação de Transmissão (Camada de Codificação de Aplicações) da TV 2.5.

| Título | ABNT NBR | Português | Inglês | Espanhol |
| :--- | :---: | :---: | :---: | :---: |
| **Parte 1: Codificação de dados** | 15606-1 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535478) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=582299) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=580174) |
| **Parte 2: Ginga-NCL para receptores fixos e móveis – Linguagem de aplicação XML para codificação de aplicações** | 15606-2 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535480) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547251) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=579062) |
| **Parte 3: Especificação de transmissão de dados** | 15606-3 | [2021](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=463784) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=579059) | [2018](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=579057) |
| **Parte 4: Ginga-J – Ambiente para a execução de aplicações procedurais** | 15606-4 | [2016 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465978) | [2016 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539913) | [2016 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=539911) |
| **Parte 5: Ginga-NCL para receptores portáteis – Linguagem de aplicação XML para codificação de aplicações** | 15606-5 | [2011 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465980) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539917) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=539915) |
| **Parte 6: Java DTV 1.3** | 15606-6 | [2010 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465982) | [2010 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539919) | 2010 |
| **Parte 7: Ginga-NCL – Diretrizes operacionais para a ABNT NBR 15606-2 e ABNT NBR 15606-5** | 15606-7 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535482) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547253) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549364) |
| **Parte 8: Ginga-J – Diretrizes operacionais para a ABNT NBR 15606-4** | 15606-8 | [2011 (2021)](http://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=465984) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=539921) | [2011 (2021)](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=539923) |
| **Parte 9: Diretrizes operacionais para a ABNT NBR 15606-1** | 15606-9 | Cancelada | Cancelada | Cancelada |
| **Parte 10: Ginga-HTML5 – Especificação do perfil Ginga HTML5** | 15606-10 | - | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547255) | [2021](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549367) |
| **Parte 11: Ginga CC WebServices – Especificação do Ginga Common Core WebServices** | 15606-11 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535486) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547257) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549369) |
| **Parte 12: Ginga CC WebServices – Diretrizes operacionais para a ABNT NBR 15606-11** | 15606-12 | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CPORT15TR34&ID=535488) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CING45WV08&ID=547259) | [2023](https://www.abntcolecao.com.br/coltv.aspx?Q=CESP28YK37&ID=549371) |

## Normas ITU-T

- [ITU-T H.761: Nested context language (NCL) and Ginga-NCL for IPTV services](http://www.itu.int/rec/T-REC-H.761)
