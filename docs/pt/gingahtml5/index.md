---
title: Sobre o Ginga-HTML5
description: Visão geral do Ginga-HTML5 (ABNT NBR 15606-10), o perfil padronizado de HTML5, CSS e APIs JavaScript para receptores de TV Digital interativa (TV 2.5 e TV 3.0).
---

# Ginga-HTML5

Explore os exemplos de Ginga-HTML5 abaixo:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html">image.html</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html">current_service.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Esta Norma (ABNT NBR 15606-10) padroniza um perfil comum de HTML5, CSS e APIs JavaScript a serem suportadas por dispositivos receptores de televisão digital interativa. O objetivo desta norma é definir um perfil que os desenvolvedores de aplicações interativas possam utilizar, assim como os requisitos necessários para os implementadores do middleware Ginga. Esta norma não especifica extensões proprietárias às tecnologias mencionadas, mas um subconjunto padronizado voltado ao desenvolvimento de aplicações para televisão interativa (TV 2.5 e TV 3.0).

Esta Norma é primordialmente destinada às entidades que estão especificando receptores e/ou padrões baseados no Ginga-HTML5. Também é destinada aos desenvolvedores de aplicações que utilizam as funcionalidades do Ginga-HTML5 e de suas APIs. A especificação do perfil HTML5 para o middleware Ginga tem como objetivo assegurar a interoperabilidade das aplicações em diferentes implementações de plataformas que o suportam.

Esta Norma não especifica a forma como o ambiente de aplicação Ginga-HTML5 deve ser implementado em um receptor em conformidade. Um fabricante de receptores pode implementar sua máquina de apresentação Ginga-HTML5 utilizando quaisquer implementações, desde que conforme com os requisitos especificados.

## Arquitetura e Ambiente de Execução

O ambiente de apresentação Ginga-HTML5 opera integrado ao núcleo comum do middleware (*Ginga Common Core*), compartilhando recursos de sintonia, planos gráficos, vídeo principal de radiodifusão e eventos de controle remoto.

- **Plano Gráfico e Resolução**: As aplicações HTML5 são renderizadas em um plano gráfico com suporte a composição alfa (transparência RGBA) sobreposto ao plano de vídeo de radiodifusão, operando tipicamente em resoluções lógicas de `1280x720` (HD) ou `1920x1080` (Full HD).
- **Ciclo de Vida da Aplicação**: As aplicações são sinalizadas por meio de tabelas de informação de aplicação (AIT - *Application Information Table*) no fluxo de transporte MPEG-2 TS (ou sinalização ROUTE/SLS na TV 3.0) ou entregues via banda larga (híbrido broadcast-broadband), podendo ser iniciadas automaticamente (*autostart*), sob demanda ou encerradas por sinalização da emissora.
- **Integração com Ginga-NCL**: As aplicações HTML5 podem executar de forma autônoma ou ser incorporadas como nós de mídia declarativos ([&lt;media&gt;](../gingancl/handbook/media.md)) em documentos Ginga-NCL.

## Perfil Técnico Suportado

| Camada | Especificações Suportadas |
| :--- | :--- |
| **Marcação** | HTML5 (W3C HTML5), incluindo elementos semânticos, `<canvas>` 2D, `<video>`, `<audio>` e `<object>` para vídeo de radiodifusão. |
| **Estilos** | CSS 2.1, CSS3 Color (opacidade/RGBA), CSS3 Backgrounds and Borders, CSS3 Transforms 2D, CSS3 Transitions, CSS3 Animations, Flexbox e Media Queries. |
| **Scripting** | ECMAScript (ES5.1 / ES6+), DOM Level 3 Events, XMLHttpRequest Level 2, Fetch API, Web Storage (`localStorage` / `sessionStorage`) e WebSockets. |
| **Formatos de Mídia** | Imagens PNG, JPEG, GIF e SVG; Áudio AAC-LC e MP3; Vídeo H.264/AVC (MP4 e MPEG-DASH), além do fluxo elementar do canal sintonizado. |
| **Fontes** | Suporte a `@font-face` (TrueType/OpenType e WOFF), além da família de fontes padrão *Tiresias* / sans-serif do receptor. |

## Integração com Ginga-CC WebServices

Aplicações HTML5 executadas no Ginga interagem com recursos de radiodifusão, configurações do receptor, reprodutores de mídia e dispositivos secundários por meio do **Ginga-CC-WebServices** (ABNT NBR 15606-11), que padroniza as APIs REST e WebSocket expostas pelo Ginga Common Core.
