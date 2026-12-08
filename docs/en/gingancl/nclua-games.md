---
title: NCLua Games
description: Interactive digital TV game development with NCL and NCLua, featuring the live GingaHero rhythm guitar game example.
---

# NCLua Games

Explore **GingaHero** (a rhythm guitar game built with NCL and Lua) in the interactive playground below:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="NCLua Games Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}">GingaHero</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Interactive TV games in Ginga-NCL combine declarative media orchestration in NCL (menus, intro screens, audio tracks, and regions) with real-time procedural gameplay in **NCLua** using the `canvas` and `event` modules.

## Further Reading

- **[GingaHero source code](https://github.com/ginga-org-br/ginga-ncl-apps-community/tree/main/ginga-hero)** (`main.ncl`, `frame/hero.lua`, `frame/menu.lua`, `frame/engine.lua`, `frame/musica.lua`).
- [NCLua Scripting and API Reference](nclua.md) (`event`, `canvas`, and `settings`).
- [&lt;media&gt;](handbook/media.md) and [&lt;causalConnector&gt;](handbook/causalconnector.md) handbook references.
