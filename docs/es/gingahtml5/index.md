---
title: Sobre Ginga-HTML5
description: Descripción general de Ginga-HTML5 (ABNT NBR 15606-10), el perfil estandarizado de HTML5, CSS y APIs JavaScript para receptores de TV Digital interactiva (TV 2.5 y TV 3.0).
---

# Ginga-HTML5

Explore el ejemplo de Ginga-HTML5 a continuación:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html'}">image.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

**Ginga-HTML5** es el entorno de presentación basado en tecnologías web del middleware Ginga, especificado por **ABNT NBR 15606-10** ([Normas](../standards.md)). En lugar de definir extensiones propietarias, establece un subconjunto estandarizado de HTML5, CSS y APIs de JavaScript orientado a la interoperabilidad de aplicaciones interactivas en receptores de TV 2.5 y TV 3.0.

## Perfil Técnico Soportado

La siguiente tabla resume las principales capas de tecnologías web perfiladas por **ABNT NBR 15606-10** (consulte la norma oficial en [Normas](../standards.md) para la lista normativa completa de elementos, propiedades y APIs):

| Capa | Especificaciones Referenciadas |
| :--- | :--- |
| **Marcado** | W3C HTML5, incluyendo elementos semánticos, `<canvas>` 2D, `<video>`, `<audio>` y SVG. |
| **Estilos** | CSS 2.1 y módulos CSS3: Color (opacidad/RGBA), Backgrounds and Borders, 2D Transforms, Transitions, Animations, Flexbox y Media Queries. |
| **Scripting y APIs Web** | ECMAScript (ES5.1 / ES6+), DOM Events, `XMLHttpRequest` / Fetch API, Web Storage (`localStorage` / `sessionStorage`), WebSockets, Web Workers y APIs de Medios Web (MSE / EME). |
| **Formatos de Medios** | Imágenes PNG, JPEG, GIF y SVG; Audio AAC-LC y MP3; Video H.264/AVC (MP4 / MPEG-DASH) además de los medios del servicio de radiodifusión. |
| **Fuentes** | `@font-face` (TrueType/OpenType y WOFF) además de la familia tipográfica predeterminada sans-serif / *Tiresias* del receptor. |
