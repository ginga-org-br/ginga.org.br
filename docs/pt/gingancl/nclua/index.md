---
title: Referência de Scripting e APIs NCLua
description: Documentação completa de NCLua (ABNT NBR 15606-2 e ITU-T H.761), cobrindo visão geral, módulos event, canvas e settings, e tutorial passo a passo.
---

# NCLua

**NCLua** é o ambiente padronizado de scripting procedural em Lua do Ginga-NCL, definido nas normas **ABNT NBR 15606-2** e **ITU-T H.761**. Ele permite adicionar lógica imperativa, gráficos 2D personalizados, comunicação de rede e controle de estado interativo em apresentações declarativas NCL.

## Exemplos Interativos

Explore os exemplos interativos de NCLua abaixo no Ginga Playground:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos NCLua do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_nclua.ncl'}">media_nclua.ncl</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/lua_canvas.ncl'}">lua_canvas.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_nclua.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

## Declarando NCLua em NCL

Um script NCLua é declarado como um objeto [&lt;media&gt;](../handbook/media.md) que referencia um arquivo `.lua` (`type="application/x-ginga-NCLua"`). A comunicação com o documento NCL ocorre por meio de âncoras [&lt;area&gt;](../handbook/area.md) (eventos de apresentação) e nós [&lt;property&gt;](../handbook/property.md) (eventos de atribuição).

```xml
<ncl>
  <head>
    <regionBase>
      <region id="rgLua" left="5%" top="70%" width="90%" height="22%" zIndex="2"/>
    </regionBase>
    <descriptorBase>
      <descriptor id="dLua" region="rgLua"/>
    </descriptorBase>
  </head>
  <body>
    <port id="pEntry" component="mScript"/>
    <media id="mScript" src="app.lua" type="application/x-ginga-NCLua" descriptor="dLua">
      <area id="aReady"/>
      <property name="score" value="0"/>
    </media>
  </body>
</ncl>
```

Quando o formatador NCL inicia `mScript`, o ambiente NCLua carrega `app.lua`, inicializa os módulos globais `canvas`, `event`, `persistent` e `settings`, e passa a despachar eventos para os tratadores Lua registrados.

## Características da API

Um aspecto comum aos módulos NCLua é o minimalismo: em vez de impor um framework rígido ou tentar esgotar todo caso de uso, eles oferecem primitivas diretas e de baixo nível:

- Não amarra o desenvolvimento de aplicações a um único modelo que pode perder sentido com a evolução do padrão e do mercado.
- A especificação é pequena, sucinta e de fácil entendimento (cerca de 30 funções e tipos).
- A implementação possui mapeamento próximo de 1:1 com o middleware, reduzindo margem para comportamentos não padronizados.
- Fomenta o desenvolvimento de *frameworks* e *game engines* portáveis construídos sobre a mesma API.
- Permite o desenvolvimento de novos exibidores (*players*) e aplicações portáveis entre receptores (*set-top boxes*).

## A Tabela `settings`

A tabela global `settings` oferece acesso direto em Lua às propriedades de ambiente reservadas do nó NCL `application/x-ginga-settings` (consulte [&lt;property&gt;](../handbook/property.md)).

| Namespace | Exemplos de Propriedades | Descrição |
| :--- | :--- | :--- |
| `system.*` | `system.language`, `system.caption`, `system.subtitle`, `system.screenSize`, `system.returnBitRate`, `system.GingaNCL.version` | Capacidades somente leitura do receptor, geometria da tela, recursos de acessibilidade e versão do exibidor. |
| `service.*` | `service.currentFocus`, `service.currentKeyMaster` | Índice do foco interativo atual e nó detentor do controle de teclas (*key master*). |
| `user.*` | `user.age`, `user.location`, `user.genre` | Propriedades do perfil do telespectador configuradas no receptor (sujeitas às permissões de privacidade). |
| `channel.*` | `channel.keyCapture`, `channel.virtualKeyboard` | Configurações de interação no escopo do canal que definem quais grupos de teclas do controle remoto são capturados pela aplicação. |
| `default.*` | `default.focusBorderColor`, `default.focusBorderWidth`, `default.selBorderColor` | Estilos visuais padrão aplicados a nós interativos em foco ou selecionados. |

```lua
local lang = settings.system.language or 'pt'
local currentFocus = settings.service.currentFocus
```

## Documentação de Lua

Materiais recomendados para estudar a linguagem Lua em paralelo com NCLua:

- **[Manual de Referência de Lua 5.1](https://www.lua.org/manual/5.1/pt/)**: Referência oficial da linguagem descrevendo tipos básicos, expressões, estruturas de controle, biblioteca padrão, ambientes de execução e corrotinas.
- **[Livro Programming in Lua (PiL)](https://www.lua.org/pil/)**: Escrito por Roberto Ierusalimschy, criador de Lua, combina abrangência com uma abordagem didática recomendada para todos os níveis.
- **[Lua Wiki](http://lua-users.org/wiki/)**: Repositório colaborativo mantido pela comunidade de usuários de Lua.
- **[Lista de Discussão de Lua (lua-l)](https://www.lua.org/lua-l.html)**: Lista oficial de discussão em inglês com participação ativa dos principais especialistas da linguagem.

## Referências

- Luiz Fernando Gomes Soares, Marcelo Ferreira Moreno e Francisco Sant'Anna. [Relating declarative hypermedia objects and imperative objects through the NCL glue language](https://dl.acm.org/doi/10.1145/1600193.1600243). *Proceedings of the 9th ACM Symposium on Document Engineering* (DocEng '09), 2009.
