---
title: Jogos em NCLua
description: Desenvolvimento de jogos interativos para TV Digital com NCL e NCLua, apresentando o exemplo executável do jogo rítmico GingaHero.
---

# Jogos em NCLua

Explore o **GingaHero** (jogo rítmico de guitarra desenvolvido em NCL e Lua) no playground interativo abaixo:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos de Jogos em NCLua no Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}">GingaHero</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Jogos para TV interativa em Ginga-NCL combinam a orquestração declarativa de mídias em NCL (telas de abertura, faixas de áudio e regiões) com a lógica procedural em tempo real em **NCLua**, utilizando os módulos `canvas` e `event`.

## Referências Complementares

- **[Código-fonte do GingaHero](https://github.com/ginga-org-br/ginga-ncl-apps-community/tree/main/ginga-hero)** (`main.ncl`, `frame/hero.lua`, `frame/menu.lua`, `frame/engine.lua`, `frame/musica.lua`).
- [Referência de Scripting e APIs NCLua](nclua.md) (`event`, `canvas` e `settings`).
- Referências do Manual NCL: [&lt;media&gt;](handbook/media.md) e [&lt;causalConnector&gt;](handbook/causalconnector.md).
