---
title: Juegos en NCLua
description: Desarrollo de juegos interactivos para TV Digital con NCL y NCLua, presentando el ejemplo ejecutable del juego rítmico GingaHero.
---

# Juegos en NCLua

Explore **GingaHero** (un juego rítmico de guitarra desarrollado con NCL y Lua) en el playground interactivo a continuación:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Juegos en NCLua en Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}">GingaHero</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Los juegos interactivos de televisión en Ginga-NCL combinan la orquestación declarativa de medios en NCL (pantallas de introducción, pistas de audio y regiones) con lógica procedimental en tiempo real en **NCLua** mediante los módulos `canvas` y `event`.

## Recursos

<div class="grid cards" markdown>

- :material-gamepad-variant: **Gly Engine**

    Ecosistema abierto de motor de juegos en Lua con soporte para Ginga/NCLua y desarrollo portátil de juegos.

    [:octicons-arrow-right-24: GitHub](https://github.com/gly-engine)

- :material-controller-classic: **ATHUS**

    Framework abierto de desarrollo de juegos en Lua y NCL para el middleware Ginga (SBTVD).

    [:octicons-arrow-right-24: GitHub](https://github.com/rmcs87/ATHUS)

</div>
