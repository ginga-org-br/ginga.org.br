---
title: Glossário Ginga & TV 3.0
description: Glossário pesquisável e referência de siglas do middleware Ginga (ISDB-Tb / TV 2.5) e da TV 3.0 brasileira (DTV+), cobrindo RF, transporte IP, sinalização, mídia e aplicações.
---

# Glossário Ginga & TV 3.0

Referência pesquisável de termos e siglas do middleware **Ginga** (ISDB-Tb / TV 2.5) e da arquitetura brasileira de **TV 3.0 (DTV+)** conforme as normas ABNT NBR 25601–25609:2025.

## Middleware Ginga e Ecossistema

| Sigla | Expansão | Definição e Referência |
| :--- | :--- | :--- |
| **ABNT** | Associação Brasileira de Normas Técnicas | Entidade nacional de normalização responsável pelas séries ABNT NBR 15606 (TV 2.5) e ABNT NBR 25601–25609 (TV 3.0) ([Normas](standards.md)). |
| **API** | *Application Programming Interface* | Interface de programação padronizada exposta pelos subsistemas do receptor (Ginga-HTML5, NCLua, Ginga-CC-WebServices) às aplicações interativas. |
| **ARIB** | *Association of Radio Industries and Businesses* | Organização japonesa de padronização responsável pela especificação original do ISDB-T adaptada pelo Brasil. |
| **ATSC** | *Advanced Television Systems Committee* | Entidade responsável pelo padrão ATSC 3.0, cujas especificações de camada física, transporte e sinalização embasam a pilha da TV 3.0 ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **DOM** | *Document Object Model* | Representação em árvore padronizada pelo W3C para documentos HTML/XML manipulados via JavaScript no [Ginga-HTML5](gingahtml5/index.md). |
| **DTV** | *Digital Television* | Sistemas de televisão digital que distribuem áudio, vídeo e dados interativos por radiodifusão terrestre, cabo ou redes IP. |
| **Ginga-CC** | *Ginga Common Core* | Núcleo comum do middleware que coordena decodificação de mídia, sintonia, planos gráficos e serviços entre os ambientes de apresentação Ginga. |
| **Ginga-CC-WebServices** | Serviços Web do Ginga Common Core | Especificação de APIs REST e WebSocket (ABNT NBR 15606-11) que expõe recursos de radiodifusão, receptor e dispositivos secundários às aplicações ([Ginga-HTML5](gingahtml5/index.md)). |
| **Ginga-HTML5** | Ambiente de Execução Ginga para Aplicações HTML5 | Perfil padronizado de HTML5, CSS e JavaScript (ABNT NBR 15606-10) para aplicações interativas de TV 2.5 e TV 3.0 ([Ginga-HTML5](gingahtml5/index.md)). |
| **Ginga-J** | Ambiente de Execução Procedural Ginga para Aplicações Java | Ambiente procedural Java DTV definido nas ABNT NBR 15606-4/6 para aplicações interativas legadas do ISDB-Tb. |
| **Ginga-NCL** | Ambiente de Execução Declarativo Ginga para Aplicações NCL | Motor de apresentação declarativa para documentos NCL e scripts NCLua (ABNT NBR 15606-2, ITU-T H.761) ([Ginga-NCL](gingancl/index.md)). |
| **ISDB-TB** | *Integrated Services Digital Broadcasting - Terrestrial Broadband* | Padrão nipo-brasileiro de TV digital terrestre (também grafado ISDB-Tb) adotado no Brasil e na América do Sul ([Normas](standards.md)). |
| **ITU-T** | *International Telecommunication Union - Telecommunication Standardization Sector* | Setor de padronização da UIT responsável por recomendações internacionais como a ITU-T H.761 para Ginga-NCL. |
| **LAViD** | Laboratório de Aplicações de Vídeo Digital | Laboratório de pesquisa da UFPB com papel central na especificação, padronização e ferramentas de referência do Ginga e da TV 3.0. |
| **Lua** | Linguagem de Script Leve | Linguagem de script embarcada criada na PUC-Rio e adotada pelo NCLua para lógica procedural em documentos NCL ([NCLua](gingancl/nclua/index.md)). |
| **NBR** | Norma Brasileira | Identificador oficial de norma técnica publicada pela ABNT ([Normas](standards.md)). |
| **NCL** | *Nested Context Language* | Linguagem declarativa modular em XML para sincronismo espaço-temporal e aplicações multimídia interativas ([Ginga-NCL](gingancl/index.md)). |
| **NCL360** | *Nested Context Language 360* | Linguagem declarativa que estende conceitos da NCL para cenas imersivas em 360° combinando vídeo 360°, mídias 2D, objetos 3D e áudio espacial em óculos de RV ([NCL360](gingancl/ncl360.md)). |
| **NCLua** | Ambiente de Script Lua Integrado à NCL | Runtime padronizado em Lua (`event`, `canvas`, `settings`) embutido em nós `<media>` NCL ([NCLua](gingancl/nclua/index.md)). |
| **PUC-Rio** | Pontifícia Universidade Católica do Rio de Janeiro | Universidade onde foram concebidos e desenvolvidos a NCL, o NCM, a linguagem Lua e o subsistema Ginga-NCL. |
| **SBTVD** | Sistema Brasileiro de Televisão Digital | Fórum e sistema nacional que coordena as especificações técnicas do ISDB-Tb, TV 2.5 e TV 3.0 (DTV+) ([Normas](standards.md)). |
| **SMIL** | *Synchronized Multimedia Integration Language* | Linguagem XML do W3C para sincronismo multimídia cuja taxonomia de transições é referenciada pelo elemento `<transition>` da NCL. |
| **UFPB** | Universidade Federal da Paraíba | Universidade sede do LAViD e instituição chave no desenvolvimento do Ginga-J, Ginga-CC e arquitetura da TV 3.0. |

## Camada Física e RF da TV 3.0

| Sigla | Expansão | Definição e Referência |
| :--- | :--- | :--- |
| **ALP** | *ATSC Link-Layer Protocol* | Protocolo de camada de enlace que encapsula pacotes IP e tabelas de sinalização sobre os quadros físicos da [Arquitetura da TV 3.0](guides/tv3.0-architecture.md). |
| **FEC** | *Forward Error Correction* | Codificação corretora de erros (LDPC/BCH) que permite ao receptor recuperar erros de bit em canais de RF sem retransmissão. |
| **LDM** | *Layered Division Multiplexing* | Técnica de multiplexação por divisão de potência que combina uma camada núcleo robusta e uma camada aprimorada no mesmo canal de RF ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **LMT** | *Link Mapping Table* | Tabela de camada de enlace que mapeia sessões IP multicast para *Physical Layer Pipes* (PLPs) específicos sobre ALP. |
| **MIMO** | *Multiple-Input Multiple-Output* | Técnica de transmissão e recepção com múltiplas antenas (2x2 com polarização cruzada na TV 3.0) que amplia capacidade e robustez do enlace. |
| **OFDM** | *Orthogonal Frequency-Division Multiplexing* | Esquema de modulação multiportadora resistente a interferência por múltiplos percursos na radiodifusão terrestre. |
| **OTA** | *Over-the-Air* | Entrega direta por radiodifusão terrestre em radiofrequência das torres transmissoras até a antena do receptor. |
| **PLP** | *Physical Layer Pipe* | Canal lógico configurável dentro de um quadro de RF com parâmetros independentes de modulação e robustez FEC ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **SFN** | *Single-Frequency Network* | Topologia de rede de frequência única na qual múltiplos transmissores sincronizados irradiam o mesmo sinal no mesmo canal de RF. |
| **SISO** | *Single-Input Single-Output* | Configuração tradicional de transmissão e recepção com antena única. |
| **STLTP** | *Studio-to-Transmitter Link Transport Protocol* | Protocolo de transporte sobre IP que conduz quadros de banda base e temporização do estúdio até os transmissores de RF ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **TxID** | *Transmitter IDentification* | Sequência exclusiva de identificação inserida no quadro de RF para identificar transmissores individuais em uma rede SFN. |

## Transporte IP e Entrega de Mídia

| Sigla | Expansão | Definição e Referência |
| :--- | :--- | :--- |
| **ALC** | *Asynchronous Layered Coding* | Protocolo multicast IP altamente escalável que serve de base ao ROUTE para entrega unidirecional de objetos em radiodifusão. |
| **DASH** | *Dynamic Adaptive Streaming over HTTP* | Padrão de streaming adaptativo (ISO/IEC 23009-1) usado tanto em banda larga quanto em radiodifusão (ROUTE/DASH) na [Arquitetura da TV 3.0](guides/tv3.0-architecture.md). |
| **HLS** | *HTTP Live Streaming* | Protocolo de streaming adaptativo sobre HTTP amplamente utilizado em fluxos OTT por banda larga. |
| **IPTV** | *Internet Protocol Television* | Distribuição de televisão sobre redes IP gerenciadas; a recomendação ITU-T H.761 padroniza o Ginga-NCL para IPTV. |
| **ISOBMFF** | *ISO Base Media File Format* | Formato contêiner (ISO/IEC 14496-12, segmentos CMAF/MP4) que transporta faixas de vídeo, áudio e legendas na TV 3.0. |
| **LCT** | *Layered Coding Transport* | Formato de cabeçalho modular utilizado por ALC e ROUTE para identificar sessões de transporte e fronteiras de objetos. |
| **MMT** | *MPEG Media Transport* | Especificação de transporte multimídia sobre IP (ISO/IEC 23008-1) alternativa ao ROUTE/DASH em ecossistemas de radiodifusão. |
| **MMTP** | *MPEG Media Transport Protocol* | Protocolo de pacotes da camada de aplicação que transporta unidades MMT sobre UDP/IP. |
| **MPD** | *Media Presentation Description* | Manifesto XML que descreve períodos, conjuntos de adaptação, representações e temporização de segmentos DASH ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **NRT** | *Non-Real Time* | Entrega por radiodifusão de arquivos, pacotes de aplicações ou mídias em cache fora da reprodução linear em tempo real. |
| **OTT** | *Over-the-Top* | Distribuição de mídia e aplicações pela internet banda larga de forma independente da rede de radiodifusão ou IPTV gerenciada. |
| **PCAP** | *Packet Capture* | Formato padrão de captura de pacotes de rede utilizado na inspeção e reprodução de fluxos IP/ROUTE/LLS da TV 3.0. |
| **ROUTE** | *Real-time Object delivery over Unidirectional Transport* | Principal protocolo de transporte IP em radiodifusão da TV 3.0 para segmentos DASH, sinalização SLS e arquivos NRT sobre UDP/IP ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **TOI** | *Transport Object Identifier* | Identificador numérico único no cabeçalho LCT/ROUTE que distingue cada arquivo ou segmento de mídia em uma sessão de transporte. |
| **VoD** | *Video on Demand* | Reprodução interativa de vídeo sob demanda entregue pelo canal de retorno em banda larga ou armazenamento NRT local. |

## Sinalização, Guias e Empacotamento de Aplicações

| Sigla | Expansão | Definição e Referência |
| :--- | :--- | :--- |
| **APD** | *Associated Procedure Description* | Descritor de metadados que especifica como o receptor obtém ou executa procedimentos associados em radiodifusão ou banda larga. |
| **BALD** | *Broadcaster Application Location Description* | Documento de sinalização da TV 3.0 que localiza os pontos de entrada e recursos das aplicações das emissoras ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **BAM** | *Bootstrap Application Manifest* | Manifesto que descreve pacotes de aplicação inicial (*bootstrap*), recursos e metadados de integridade entregues aos receptores TV 3.0. |
| **BAMT** | *Bootstrap Application Manifest Table* | Tabela de sinalização de baixo nível que referencia aplicações iniciais das emissoras para partida rápida centrada em aplicativos na TV 3.0 ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **CDT** | *Certification Data Table* | Tabela de sinalização que distribui certificados digitais e âncoras de confiança para validar sinalizações e aplicações assinadas. |
| **DWD** | *Distribution Window Description* | Metadado de sinalização que define janelas temporais nas quais distribuições de conteúdo em radiodifusão ou banda larga estão ativas. |
| **ECG** | *Electronic Content Guide* | Catálogo interativo de programação linear e conteúdos sob demanda apresentado pelas aplicações de emissoras na TV 3.0. |
| **EPG** | *Electronic Programming Guide* | Guia eletrônico tradicional com a grade de horários e programas da televisão linear. |
| **ESG** | *Electronic Service Guide* | Serviço padronizado de metadados sobre IP que descreve os serviços e grades disponíveis por radiodifusão e banda larga na TV 3.0 ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **HELD** | *HTML Entry pages Location Description* | Documento XML da SLS que informa as URLs de entrada e gatilhos de ciclo de vida de aplicações HTML5/Ginga das emissoras. |
| **LLS** | *Low-Level Signaling* | Tabelas de sinalização rápida sobre UDP/IP (como SLT, BAMT, RRT, AEAT, CDT, RSAT e TBSAT) para sintonia ágil e descoberta inicial de serviços ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **RRT** | *Rating Region Table* | Tabela LLS que define dimensões regionais de classificação indicativa e controle parental. |
| **RSAT** | *Regional Service Availability Table* | Tabela LLS que declara a disponibilidade regional dos serviços de radiodifusão nas áreas de cobertura dos transmissores. |
| **S-TSID** | *Service-based Transport Session Instance Description* | Documento XML da SLS que mapeia arquivos de mídia e aplicações de um serviço às respectivas sessões de transporte LCT/ROUTE. |
| **SGDD** | *Service Guide Delivery Descriptor* | Descritor que anuncia as unidades de entrega do ESG disponíveis e suas versões atualizadas via ROUTE. |
| **SGDU** | *Service Guide Delivery Unit* | Unidade empacotada de metadados ESG contendo fragmentos de serviços, programação e conteúdos. |
| **SLS** | *Service Layer Signaling* | Conjunto de metadados XML por serviço (USBD, S-TSID, MPD, HELD, BALD) entregue via ROUTE para aquisição de mídia e aplicações ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **SLT** | *Service List Table* | Tabela LLS principal que enumera todos os serviços de radiodifusão e seus endereços IP multicast de SLS. |
| **TBSAT** | *Transmitter's Best Server Area Table* | Tabela LLS que auxilia o receptor na seleção do melhor transmissor e serviço regional em redes com múltiplos transmissores. |
| **USBD** | *User Service Bundle Description* | Documento XML raiz da SLS que vincula um serviço de radiodifusão ao seu S-TSID, MPD e sinalização de aplicações interativas. |

## Vídeo, Áudio, Legendas e DRM

| Sigla | Expansão | Definição e Referência |
| :--- | :--- | :--- |
| **AVC** | *Advanced Video Coding* | Padrão de compressão de vídeo H.264 (ISO/IEC 14496-10) empregado no ISDB-Tb / TV 2.5 e em fluxos alternativos de banda larga. |
| **CENC** | *Common Encryption* | Padrão ISO/IEC 23001-7 que permite que um único fluxo ISOBMFF criptografado seja decifrado por múltiplos sistemas DRM. |
| **EME** | *Encrypted Media Extensions* | API W3C para decifragem de mídia protegida em elementos HTML5 `<video>` e `<audio>` ([Ginga-HTML5](gingahtml5/index.md)). |
| **HDR** | *High Dynamic Range* | Formato de vídeo com ampla faixa dinâmica de luminância e volume de cor (PQ / HLG) suportado pelos perfis de vídeo da TV 3.0. |
| **HEVC** | *High Efficiency Video Coding* | Codec de vídeo H.265 (ISO/IEC 23008-2) com maior eficiência de compressão que o AVC para transmissões UHD/HDR. |
| **HLG** | *Hybrid Log-Gamma* | Função de transferência HDR retrocompatível (ITU-R BT.2100) adequada à radiodifusão terrestre ao vivo. |
| **IMSC1** | *Internet Media Subtitles and Captions 1* | Perfil TTML do W3C padronizado para legendas ocultas (*closed captions*) e legendas em fluxos IP/DASH da TV 3.0 ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **LCEVC** | *Low Complexity Enhancement Video Coding* | Codec de camada de aprimoramento MPEG-5 Parte 2 (ISO/IEC 23094-2) combinado a codecs base (como VVC) na arquitetura de vídeo da TV 3.0 brasileira. |
| **V3C** | *Visual Volumetric Video-based Coding* | Estrutura ISO/IEC 23090-5 para compressão de mídia visual volumétrica e imersiva. |
| **VVC** | *Versatile Video Coding* | Codec de vídeo de nova geração H.266 (ISO/IEC 23090-3) selecionado como padrão principal de codificação de vídeo da TV 3.0 brasileira ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **WebVTT** | *Web Video Text Tracks* | Formato textual do W3C para legendas suportado em elementos HTML5 `<track>`. |

## Plataforma de Aplicações, Receptores, Alertas e Privacidade

| Sigla | Expansão | Definição e Referência |
| :--- | :--- | :--- |
| **AEA** | *Advanced Emergency informAtion* | Arquitetura de alertas de emergência multimídia avançados para receptores TV 3.0 ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **AEA-MF** | *Advanced Emergency informAtion Message Format* | Formato estruturado de mensagem que transporta texto rico, áudio, mapas e orientações para alertas AEA. |
| **AEAT** | *Advanced Emergency informAtion Table* | Tabela LLS que entrega alertas de emergência ativos diretamente aos receptores para ativação e exibição imediatas. |
| **AoP** | *Application-oriented Platform* | Camada de software do receptor TV 3.0 que executa aplicações padronizadas das emissoras (DTV+ / Ginga) no modelo orientado a aplicativos ([Arquitetura da TV 3.0](guides/tv3.0-architecture.md)). |
| **BDR** | *Built-in Display Receiver* | Televisor integrado com sintonizador de TV digital e painel de exibição incorporados. |
| **CAP** | *Common Alerting Protocol* | Padrão XML OASIS para intercâmbio de avisos públicos e alertas de emergência entre a defesa civil e as emissoras. |
| **GTW** | *Gateway* | Dispositivo receptor residencial que sintoniza sinais terrestres de RF e redistribui fluxos IP para telas conectadas via LAN/Wi-Fi. |
| **LGPD** | Lei Geral de Proteção de Dados Pessoais | Legislação federal brasileira (Lei nº 13.709/2018) que regula o consentimento do usuário e o tratamento de dados pessoais na TV interativa e em portais web. |
| **OSN** | *OnscreenMessageNotification* | Interface de notificação do receptor para exibir mensagens de emergência ou sistema sobre a reprodução ativa. |
| **PRP** | *Proprietary Receiver Platform* | Camada proprietária do sistema operacional do fabricante da Smart TV que coexiste com a AoP padronizada. |
| **PRRD** | *Privacy Record Request Description* | Descritor de metadados de privacidade da TV 3.0 que permite às aplicações declarar e solicitar permissões de dados de forma transparente conforme a LGPD. |
| **RP** | *Receiver Platform (AoP + PRP)* | Arquitetura completa de software do receptor TV 3.0, combinando a *Application-oriented Platform* padronizada e a *Proprietary Receiver Platform*. |
| **STB** | *Set-top Box* | Unidade receptora/conversora externa de TV digital conectada a um televisor via HDMI. |
