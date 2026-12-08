---
title: About Ginga-HTML5
description: Overview of Ginga-HTML5 (ABNT NBR 15606-10), the standardized HTML5, CSS, and JavaScript presentation profile for interactive TV 2.5 and TV 3.0 receivers.
---

# Ginga-HTML5

Explore the Ginga-HTML5 example below:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html'}">image.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

**Ginga-HTML5** is the web-based presentation environment of the Ginga middleware, specified by **ABNT NBR 15606-10** ([Standards](../standards.md)). Rather than defining proprietary extensions, it establishes a standardized subset of HTML5, CSS, and JavaScript APIs tailored for interoperable interactive applications on TV 2.5 and TV 3.0 receivers.

## Supported Technical Profile

The table below summarizes the main web technology layers profiled by **ABNT NBR 15606-10** (refer to the official standard in [Standards](../standards.md) for the complete normative list of elements, properties, and APIs):

| Layer | Referenced Specifications |
| :--- | :--- |
| **Markup** | W3C HTML5, including semantic elements, 2D `<canvas>`, `<video>`, `<audio>`, and SVG. |
| **Styling** | CSS 2.1 and CSS3 modules: Color (opacity/RGBA), Backgrounds and Borders, 2D Transforms, Transitions, Animations, Flexbox, and Media Queries. |
| **Scripting & Web APIs** | ECMAScript (ES5.1 / ES6+), DOM Events, `XMLHttpRequest` / Fetch API, Web Storage (`localStorage` / `sessionStorage`), WebSockets, Web Workers, and Web Media APIs (MSE / EME). |
| **Media Formats** | PNG, JPEG, GIF, and SVG images; AAC-LC and MP3 audio; H.264/AVC video (MP4 / MPEG-DASH) alongside broadcast service media. |
| **Fonts** | `@font-face` (TrueType/OpenType and WOFF) in addition to the receiver's default sans-serif / *Tiresias* font family. |
