---
title: Sobre o Ginga-HTML5
description: Visão geral do Ginga-HTML5 (ABNT NBR 15606-10), o perfil padronizado de HTML5, CSS e APIs JavaScript para receptores de TV Digital interativa (TV 2.5 e TV 3.0).
---

# Ginga-HTML5

Explore o exemplo de Ginga-HTML5 abaixo:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html'}">image.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

O **Ginga-HTML5** é o ambiente de apresentação baseado em tecnologias web do middleware Ginga, especificado pela **ABNT NBR 15606-10** ([Normas](../standards.md)). Em vez de definir extensões proprietárias, a norma estabelece um subconjunto padronizado de HTML5, CSS e APIs JavaScript voltado à interoperabilidade de aplicações interativas em receptores de TV 2.5 e TV 3.0.

## Perfil Técnico Suportado

A tabela abaixo resume as principais camadas de tecnologias web perfiladas pela **ABNT NBR 15606-10** (consulte a norma oficial em [Normas](../standards.md) para a lista normativa completa de elementos, propriedades e APIs):

| Camada | Especificações Referenciadas |
| :--- | :--- |
| **Marcação** | W3C HTML5, incluindo elementos semânticos, `<canvas>` 2D, `<video>`, `<audio>` e SVG. |
| **Estilos** | CSS 2.1 e módulos CSS3: Color (opacidade/RGBA), Backgrounds and Borders, 2D Transforms, Transitions, Animations, Flexbox e Media Queries. |
| **Scripting e APIs Web** | ECMAScript (ES5.1 / ES6+), DOM Events, `XMLHttpRequest` / Fetch API, Web Storage (`localStorage` / `sessionStorage`), WebSockets, Web Workers e APIs de Mídia Web (MSE / EME). |
| **Formatos de Mídia** | Imagens PNG, JPEG, GIF e SVG; Áudio AAC-LC e MP3; Vídeo H.264/AVC (MP4 / MPEG-DASH), além da mídia do serviço de radiodifusão. |
| **Fontes** | `@font-face` (TrueType/OpenType e WOFF), além da família tipográfica padrão sans-serif / *Tiresias* do receptor. |
