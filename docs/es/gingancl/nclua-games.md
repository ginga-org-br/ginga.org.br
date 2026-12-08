---
title: Juegos en NCLua
description: Desarrollo de juegos interactivos para TV Digital con NCL y NCLua, presentando el ejemplo ejecutable del juego rítmico GingaHero.
---

# Juegos en NCLua

Explore **GingaHero** (un juego rítmico de guitarra desarrollado con NCL y Lua) en el playground interactivo a continuación:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Juegos en NCLua en Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}">GingaHero</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Los juegos interactivos de televisión en Ginga-NCL combinan la orquestación declarativa de medios en NCL (pantallas de introducción, pistas de audio y regiones) con lógica procedimental en tiempo real en **NCLua** mediante los módulos `canvas` y `event`.

## Lecturas Complementarias

- **[Código fuente de GingaHero](https://github.com/ginga-org-br/ginga-ncl-apps-community/tree/main/ginga-hero)** (`main.ncl`, `frame/hero.lua`, `frame/menu.lua`, `frame/engine.lua`, `frame/musica.lua`).
- [Referencia de Scripting y APIs NCLua](nclua.md) (`event`, `canvas` y `settings`).
- Referencias del Manual NCL: [&lt;media&gt;](handbook/media.md) y [&lt;causalConnector&gt;](handbook/causalconnector.md).
