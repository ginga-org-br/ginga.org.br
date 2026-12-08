---
title: Referência de Scripting e APIs NCLua
description: Referência completa de NCLua (ABNT NBR 15606-2 e ITU-T H.761), cobrindo a ponte de eventos NCL-Lua, módulo event, API gráfica canvas e tabela settings.
---

# Referência de Scripting e APIs NCLua

Explore os exemplos interativos de NCLua abaixo, incluindo o **GingaHero** (jogo rítmico de guitarra desenvolvido em NCL e Lua):

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos NCLua do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl">GingaHero</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_nclua.ncl">media_nclua.ncl</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/lua_canvas.ncl">lua_canvas.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/ginga-ncl-apps-community/main/ginga-hero/main.ncl"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

**NCLua** é o ambiente padronizado de scripting procedural em Lua do Ginga-NCL, definido nas normas **ABNT NBR 15606-2** e **ITU-T H.761**. Ele permite adicionar lógica imperativa, gráficos 2D personalizados, comunicação de rede e controle de estado interativo em apresentações declarativas NCL.

## Declarando NCLua em NCL

Um script NCLua é declarado como um objeto [&lt;media&gt;](handbook/media.md) que referencia um arquivo `.lua` (`type="application/x-ginga-NCLua"`). A comunicação com o documento NCL ocorre por meio de âncoras [&lt;area&gt;](handbook/area.md) (eventos de apresentação) e nós [&lt;property&gt;](handbook/property.md) (eventos de atribuição).

```xml
<?xml version="1.0" encoding="ISO-8859-1"?>
<ncl id="ncluaApp" xmlns="http://www.ncl.org.br/NCL3.0/EDTVProfile">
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

Quando o formatador NCL inicia `mScript`, o ambiente NCLua carrega `app.lua`, inicializa os módulos globais `canvas`, `event` e `settings`, e passa a despachar eventos para os tratadores Lua registrados.

## O Módulo `event`

O módulo `event` implementa um laço de eventos assíncrono que integra o formatador NCL, teclas do controle remoto, temporizadores e conexões de rede.

### Funções do Módulo

| Função | Assinatura | Descrição |
| :--- | :--- | :--- |
| `event.register` | `event.register([pos,] func [, class, ...])` | Registra uma função tratadora `func(evt)` para receber eventos, opcionalmente na posição `pos` e filtrada por `class` e campos específicos da classe. |
| `event.unregister` | `event.unregister(func)` | Remove uma função tratadora previamente registrada da lista de despacho. |
| `event.post` | `event.post([dst,] evt)` | Envia uma tabela de evento `evt` para o formatador NCL (`dst = 'out'`, padrão) ou para a fila interna do próprio script (`dst = 'in'`). |
| `event.timer` | `event.timer(time, func)` | Agenda a execução única de `func()` após `time` milissegundos; retorna uma função para cancelar o temporizador. |
| `event.uptime` | `event.uptime()` | Retorna o tempo decorrido em milissegundos desde o início da execução do script NCLua. |

### Classes de Eventos Padronizadas

| Classe | Campos Principais | Descrição |
| :--- | :--- | :--- |
| `ncl` | `type` (`presentation`, `attribution`, `selection`), `action` (`start`, `stop`, `pause`, `resume`, `abort`), `label`, `name`, `value` | Faz a ponte entre eventos de [&lt;area&gt;](handbook/area.md) e [&lt;property&gt;](handbook/property.md) do documento NCL e o código Lua. |
| `key` | `type` (`press`, `release`), `key` (`RED`, `GREEN`, `YELLOW`, `BLUE`, `CURSOR_UP`, `CURSOR_DOWN`, `CURSOR_LEFT`, `CURSOR_RIGHT`, `ENTER`, `BACK`, `0`–`9`) | Entrega eventos de pressionamento e liberação das teclas do controle remoto quando o objeto NCLua possui foco. |
| `tcp` | `type` (`connect`, `disconnect`, `data`), `host`, `port`, `connection`, `value`, `error` | Fornece conectividade assíncrona de cliente TCP pelo canal de retorno. |
| `http` | `type` (`response`), `method`, `url`, `headers`, `body`, `code`, `error` | Realiza e recebe requisições HTTP/HTTPS assíncronas (ABNT NBR 15606-2 / NCL 3.1+). |
| `user` | Campos livres definidos pela aplicação | Permite sinalização interna de eventos entre módulos Lua usando `event.post('in', { class = 'user', ... })`. |
| `si` | `type`, `section`, `pid`, `data` | Entrega notificações de tabelas de Informações de Serviço (SI) e PSI do fluxo de radiodifusão quando suportado pelo receptor. |

### Tratando Eventos NCL e de Teclado

```lua
local score = 0

local function onNclEvent(evt)
  if evt.type == 'attribution' and evt.name == 'score' and evt.action == 'start' then
    score = tonumber(evt.value) or 0
    event.post('out', {
      class = 'ncl',
      type = 'attribution',
      name = 'score',
      action = 'stop',
      value = tostring(score),
    })
  end
end

local function onKeyEvent(evt)
  if evt.type == 'press' and evt.key == 'RED' then
    score = score + 10
    event.post('out', {
      class = 'ncl',
      type = 'presentation',
      label = 'aReady',
      action = 'start',
    })
  end
end

event.register(onNclEvent, 'ncl')
event.register(onKeyEvent, 'key')
```

## O Módulo `canvas`

O objeto global `canvas` representa a superfície gráfica alocada à [&lt;region&gt;](handbook/region.md) do elemento [&lt;media&gt;](handbook/media.md) NCLua. As operações de desenho são acumuladas em um buffer fora da tela até que `canvas:flush()` envie o resultado para o plano gráfico.

### Métodos do Canvas

| Método | Assinatura | Descrição |
| :--- | :--- | :--- |
| `canvas:new` | `canvas:new(img_path)` ou `canvas:new(w, h)` | Cria um novo canvas auxiliar carregado a partir de um arquivo de imagem ou inicializado com largura `w` e altura `h`. |
| `canvas:attrSize` | `w, h = canvas:attrSize()` | Retorna a largura e a altura do canvas em pixels. |
| `canvas:attrColor` | `canvas:attrColor(r, g, b, a)` ou `canvas:attrColor(name)` | Consulta ou define a cor ativa de desenho em RGBA (`0`–`255`) ou por nome (por exemplo, `'white'`, `'blue'`). |
| `canvas:attrFont` | `canvas:attrFont(face, size [, style])` | Consulta ou define a família tipográfica (por exemplo, `'Tiresias'`), tamanho em pontos e estilo opcional (`'bold'`, `'italic'`, `'bold-italic'`). |
| `canvas:drawRect` | `canvas:drawRect(mode, x, y, w, h)` | Desenha um retângulo em `(x, y)` com dimensões `(w, h)` usando `mode` `'fill'` (preenchido) ou `'frame'` (contorno). |
| `canvas:drawText` | `canvas:drawText(x, y, text)` | Renderiza `text` na posição `(x, y)` com a cor e a fonte ativas. |
| `canvas:compose` | `canvas:compose(x, y, src [, sx, sy, sw, sh])` | Compõe outro canvas `src` (ou um recorte retangular dele) sobre o canvas atual na posição `(x, y)`. |
| `canvas:clear` | `canvas:clear([x, y, w, h])` | Limpa todo o canvas ou o retângulo especificado usando a cor ativa atual. |
| `canvas:flush` | `canvas:flush()` | Envia todas as operações de desenho pendentes para exibição no plano gráfico do receptor. |

### Desenhando um Banner Interativo

```lua
local function redraw(message)
  local w, h = canvas:attrSize()
  canvas:attrColor(0, 0, 0, 0)
  canvas:clear()

  canvas:attrColor(12, 36, 97, 220)
  canvas:drawRect('fill', 0, 0, w, h)

  canvas:attrColor(255, 255, 255, 255)
  canvas:attrFont('Tiresias', 28, 'bold')
  canvas:drawText(24, math.floor(h / 2) - 14, message)
  canvas:flush()
end

redraw('Pressione VERMELHO para interagir')

event.timer(5000, function()
  redraw('Tempo ativo: ' .. tostring(event.uptime()) .. ' ms')
end)
```

## A Tabela `settings`

A tabela global `settings` oferece acesso direto em Lua às propriedades de ambiente reservadas do nó NCL `application/x-ginga-settings` (consulte [&lt;property&gt;](handbook/property.md)).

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

## Referências Complementares

- Código-fonte completo do **[GingaHero](https://github.com/ginga-org-br/ginga-ncl-apps-community/tree/main/ginga-hero)** em NCL + Lua (`main.ncl`, `frame/hero.lua`, `frame/menu.lua`, `frame/engine.lua`, `frame/musica.lua`).
- [Visão Geral do Ginga-NCL](index.md) e Relatório Técnico PUC-Rio *Part 10: Imperative Objects in NCL (The NCLua Scripting Language)*.
- Referências do Manual NCL: [&lt;media&gt;](handbook/media.md), [&lt;area&gt;](handbook/area.md) e [&lt;property&gt;](handbook/property.md).
- [Normas ABNT NBR 15606-2](../standards.md).
