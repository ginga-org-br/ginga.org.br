---
title: Tutorial de NCLua
description: Tutorial passo a passo de NCLua com seis exemplos práticos cobrindo modelo de execução, propriedades, controle remoto, canvas, animações e conexões TCP.
---

# Tutorial de NCLua

*Por Francisco Sant'Anna (UERJ)*

Este tutorial é o ponto de partida para desenvolver aplicações interativas para TV Digital que utilizam Lua como linguagem de *script* para documentos NCL, os chamados *scripts NCLua*.

Pré-requisitos recomendados:

- Linguagem NCL (consulte a [Visão Geral do Ginga-NCL](../index.md)).
- Noções básicas de lógica de programação.
- Linguagem Lua (pode ser estudada em paralelo com o tutorial usando a [Documentação de Lua](index.md#documentacao-de-lua)).

## Exemplo 1: Modelo de Execução

**Objetivo:** Mostrar o modelo de execução orientado a eventos de NCLua.

**Download:** [exemplo_01.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_01.zip) ([código-fonte](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_01))

### Comportamento Esperado

Ao iniciar o documento NCL, três nós NCLua são iniciados:

- O primeiro é um script vazio (sem nenhuma linha de código), sem tratador de eventos.
- O segundo registra um tratador que sinaliza fim natural imediatamente ao receber `start`.
- O terceiro registra um tratador que cria um temporizador de 3 segundos e sinaliza fim natural ao expirar.

Associado a cada NCLua há um botão verde (exibido enquanto o NCLua executa) e um botão vermelho (exibido quando o NCLua termina):

- O primeiro NCLua nunca termina e seu botão verde permanece visível indefinidamente.
- O segundo termina imediatamente e seu botão vermelho é exibido.
- O terceiro exibe o botão verde e, após 3 segundos, muda para o botão vermelho.

### Considerações

Um NCLua só é executado a partir de um documento NCL e segue o mesmo ciclo de vida de qualquer outro objeto de mídia:

```xml
<port id="entryPoint" component="lua1"/>
<link xconnector="onBeginStart">
  <bind role="onBegin" component="lua1"/>
  <bind role="start" component="lua2"/>
  <bind role="start" component="lua3"/>
</link>
```

Os elos NCL operam sob causalidade com base na máquina de estados de eventos:

![](/assets/nclua/state.png){ style="display: block; margin: 1rem auto; max-width: 480px; width: 100%; background: #ffffff; padding: 0.5rem; border-radius: 8px;" }

- **Condições** são passivas: o formatador aguarda a transição (por exemplo, uma transição espontânea enviada no sentido **NCLua -> formatador**).
- **Ações** são ativas: o formatador ordena uma transição no objeto de mídia (**formatador -> NCLua**).

Por meio do [módulo `event`](event.md), todo NCLua registra uma função tratadora que recebe eventos como:

```lua
evt = {
  class = 'ncl',
  type = 'presentation',
  action = 'start',
}
```

Para sinalizar seu término natural ao formatador (**NCLua -> formatador**), o script chama `event.post`:

```lua
event.post {
  class = 'ncl',
  type = 'presentation',
  action = 'stop',
}
```

#### Primeiro NCLua (`1.lua`)

```lua
-- vazio
```

Como nenhum tratador é registrado, o script nunca sinaliza fim natural e o primeiro botão verde permanece na tela.

#### Segundo NCLua (`2.lua`)

```lua
function handler(evt)
  event.post {
    class = 'ncl',
    type = 'presentation',
    action = 'stop',
  }
end

event.register(handler)
```

Ao receber o evento inicial de `start`, o script imediatamente sinaliza seu término natural.

#### Terceiro NCLua (`3.lua`)

```lua
function handler(evt)
  event.timer(3000, function()
    event.post {
      class = 'ncl',
      type = 'presentation',
      action = 'stop',
    }
  end)
end

event.register(handler)
```

Ao receber `start`, registra um *timer* de 3000 ms que sinaliza o término ao expirar. Todo o código fora do tratador é apenas um inicializador executado antes de qualquer evento; ações associadas ao `start` devem ficar dentro do tratador.

### Exercícios (Exemplo 1)

- Use `explicitDur` para forçar o término do primeiro NCLua e encerrar a apresentação.
- Substitua o primeiro NCLua por uma cópia do terceiro e crie um laço em NCL alternando a execução entre ambos.

## Exemplo 2: Contador de Cliques

**Objetivos:** Mostrar o uso de Lua como extensão à NCL para tarefas de processamento e introduzir eventos de atribuição (`property`) na integração NCL-Lua.

**Download:** [exemplo_02.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_02.zip) ([código-fonte](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_02))

### Comportamento Esperado

O botão *Click It* é exibido em quatro momentos diferentes. Se o usuário selecioná-lo pelo menos três vezes, ao final é exibido *You win*; caso contrário, *You lose*.

### Considerações

NCL é declarativa e focada em sincronismo, sem primitivas aritméticas. Usando Lua, basta declarar as propriedades `inc` e `counter` no nó NCLua:

```xml
<media id="clicks" src="clicks.lua">
  <property name="inc"/>
  <property name="counter"/>
</media>
```

Ao selecionar o botão, um elo interrompe o botão e dispara `set` em `inc` com valor `1`:

```xml
<link xconnector="onSelectionStopSet">
  <bind role="onSelection" component="button"/>
  <bind role="stop" component="button"/>
  <bind role="set" component="clicks" interface="inc">
    <bindParam name="var" value="1"/>
  </bind>
</link>
```

```xml
<causalConnector id="onSelectionStopSet">
  <simpleCondition role="onSelection"/>
  <connectorParam name="var"/>
  <compoundAction operator="seq">
    <simpleAction role="stop"/>
    <simpleAction role="set" value="$var"/>
  </compoundAction>
</causalConnector>
```

Ao final da exibição, um elo testa se `counter >= 3`:

```xml
<link xconnector="onCondGteBeginStart">
  <linkParam name="var" value="3"/>
  <bind role="onBegin" component="video" interface="areaTotal"/>
  <bind role="attNodeTest" component="clicks" interface="counter"/>
  <bind role="start" component="win"/>
</link>
```

```xml
<causalConnector id="onCondGteBeginStart">
  <connectorParam name="var"/>
  <compoundCondition operator="and">
    <simpleCondition role="onBegin"/>
    <assessmentStatement comparator="gte">
      <attributeAssessment role="attNodeTest" eventType="attribution" attributeType="nodeProperty"/>
      <valueAssessment value="$var"/>
    </assessmentStatement>
  </compoundCondition>
  <simpleAction role="start"/>
</causalConnector>
```

A ação `set` chega ao NCLua como um evento `attribution` com `action = 'start'` (consulte a [classe `'ncl'`](event.md#classe-ncl)). Como as propriedades são mantidas pelo formatador NCL, o script deve notificar a atualização de `counter`:

```lua
counter = 0
local counterEvt = {
  class = 'ncl',
  type = 'attribution',
  property = 'counter',
}

function handler(evt)
  if evt.class ~= 'ncl' then return end
  if evt.type ~= 'attribution' then return end
  if evt.property ~= 'inc' then return end

  counter = counter + evt.value

  event.post {
    class = 'ncl',
    type = 'attribution',
    property = 'inc',
    action = 'stop',
  }

  counterEvt.value = counter
  counterEvt.action = 'start'
  event.post(counterEvt)
  counterEvt.action = 'stop'
  event.post(counterEvt)
end

event.register(handler)
```

### Exercícios (Exemplo 2)

- Tente implementar o mesmo comportamento apenas em NCL puro.
- Faça com que quanto mais tarde os botões aparecerem, maior seja o incremento no contador.

## Exemplo 3: Gráficos e Controle Remoto

**Objetivos:** Introduzir a classe de eventos [`'key'`](event.md#classe-key) e o módulo gráfico [`canvas`](canvas.md).

**Download:** [exemplo_03.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_03.zip) ([código-fonte](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_03))

### Comportamento Esperado

Um jogo simples no qual o usuário movimenta um macaco com as setas do controle remoto até alcançar uma banana; ao colidir, o documento exibe o botão de vitória.

### Considerações

A comunicação com o documento NCL ocorre apenas na entrada (`<port>`) e quando a âncora `fim` é sinalizada:

```xml
<port id="entryPoint" component="lua"/>
<link xconnector="onBeginStart">
  <bind role="onBegin" component="lua" interface="fim"/>
  <bind role="start" component="win"/>
</link>
```

No script Lua, [`canvas:new`](canvas.md#canvasnew) carrega as imagens e armazena imagem, posição e tamanho em tabelas Lua:

```lua
local img = canvas:new('monkey.png')
local dx, dy = img:attrSize()
local monkey = { img = img, x = 10, y = 10, dx = dx, dy = dy }
```

A função `redraw` limpa o fundo com [`canvas:drawRect`](canvas.md#canvasdrawrect), compõe os sprites com [`canvas:compose`](canvas.md#canvascompose) e atualiza a tela com [`canvas:flush`](canvas.md#canvasflush):

```lua
function redraw()
  canvas:attrColor('black')
  canvas:drawRect('fill', 0, 0, canvas:attrSize())
  canvas:compose(banana.x, banana.y, banana.img)
  canvas:compose(monkey.x, monkey.y, monkey.img)
  canvas:flush()
end
```

O tratador de eventos filtra pressionamentos de teclas direcionais (`evt.class == 'key'` e `evt.type == 'press'`):

```lua
if evt.class == 'key' and evt.type == 'press' then
  if evt.key == 'CURSOR_UP' then
    monkey.y = monkey.y - 10
  elseif evt.key == 'CURSOR_DOWN' then
    monkey.y = monkey.y + 10
  elseif evt.key == 'CURSOR_LEFT' then
    monkey.x = monkey.x - 10
  elseif evt.key == 'CURSOR_RIGHT' then
    monkey.x = monkey.x + 10
  end
end
```

Ao detectar colisão (`collide(monkey, banana)`), o NCLua dispara a âncora `fim` e ignora eventos subsequentes:

```lua
if collide(monkey, banana) then
  event.post {
    class = 'ncl',
    type = 'presentation',
    area = 'fim',
    action = 'start',
  }
  IGNORE = true
end
```

### Exercícios (Exemplo 3)

- Inclua uma barreira na cena que o macaco não consiga atravessar.
- Após o disparo da âncora `fim`, ignore eventos futuros usando uma ação de `pause` comandada pelo NCL.

## Exemplo 4: Animações

**Objetivo:** Exemplificar o uso da classe [`'user'`](event.md#classe-user), de [`event.uptime`](event.md#eventuptime) e de [`canvas:attrCrop`](canvas.md#canvasattrcrop) para implementar animações sem bloquear o laço de eventos.

**Download:** [exemplo_04.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_04.zip) ([código-fonte](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_04))

### Comportamento Esperado

Um corredor animado atravessa a tela da linha de largada até a linha de chegada.

### Considerações

NCLua não possui *multi-threading* e um *loop* dentro do tratador bloquearia todos os demais eventos. A solução é realimentar o tratador postando eventos internos da classe `user` com o instante anterior obtido via `event.uptime()`:

```lua
function handler(evt)
  if (evt.class == 'ncl' and evt.type == 'presentation' and evt.action == 'start')
    or evt.class == 'user' then
    local now = event.uptime()

    if evt.time then
      local dt = now - evt.time
      runner.x = runner.x + dt / 50
    end

    if runner.x < END then
      event.post('in', { class = 'user', time = now })
    end

    runner.frame = math.floor(runner.x / 5) % 2
    redraw()
  end
end
```

A função `redraw` recorta um dos dois quadros da tira de animação com [`canvas:attrCrop`](canvas.md#canvasattrcrop) antes de compô-lo na tela:

```lua
function redraw()
  canvas:attrColor('black')
  canvas:drawRect('fill', 0, 0, dx, dy)

  canvas:attrColor('white')
  canvas:drawRect('fill', INI, 0, 8, dy)
  canvas:drawRect('fill', END, 0, 8, dy)

  local dx2 = runner.dx / 2
  runner.img:attrCrop(runner.frame * dx2, 0, dx2, runner.dy)
  canvas:compose(runner.x, runner.y, runner.img)
  canvas:flush()
end
```

![](/assets/nclua/runner.png){ style="display: block; margin: 1rem auto; background: #ffffff; padding: 0.5rem; border-radius: 8px;" }

### Exercícios (Exemplo 4)

- Adicione um terceiro quadro à imagem do corredor para suavizar o movimento.
- Inclua um segundo corredor com velocidade aleatória e sinalize ao NCL o vencedor da corrida.
- Experimente reescrever a animação usando corrotinas de Lua.

## Exemplo 5: Passagem de Valores

**Objetivo:** Explorar a passagem de valores de propriedades entre nós NCLua reusáveis (caixa-preta).

**Download:** [exemplo_05.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_05.zip) ([código-fonte](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_05))

### Comportamento Esperado

Um campo de entrada (`input.lua`) e dois campos de saída (`output.lua`) são exibidos. Enquanto o usuário digita, `output1` é atualizado em tempo real; ao pressionar `ENTER`, o valor é copiado para `output2`.

### Considerações

O autor do documento NCL precisa conhecer apenas a interface de propriedades e âncoras de cada componente:

```xml
<media id="input" src="input.lua" descriptor="dsInput">
  <area id="select"/>
  <property name="text"/>
</media>

<media id="output1" src="output.lua" descriptor="dsOutput1">
  <property name="text"/>
</media>

<media id="output2" src="output.lua" descriptor="dsOutput2">
  <property name="text"/>
</media>
```

O vínculo com `role="get"` consulta a propriedade `text` de `input` e a expõe em `$get` para o `bind` de `set`:

```xml
<link xconnector="onEndAttributionSet">
  <bind role="onEndAttribution" component="input" interface="text"/>
  <bind role="set" component="output1" interface="text">
    <bindParam name="var" value="$get"/>
  </bind>
  <bind role="get" component="input" interface="text"/>
</link>

<link xconnector="onBeginSet">
  <bind role="onBegin" component="input" interface="select"/>
  <bind role="set" component="output2" interface="text">
    <bindParam name="var" value="$get"/>
  </bind>
  <bind role="get" component="input" interface="text"/>
</link>
```

## Exemplo 6: Conexões TCP

**Objetivo:** Introduzir o uso da classe de eventos [`'tcp'`](event.md#classe-tcp) pelo canal de retorno.

**Download:** [exemplo_06.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_06.zip) ([código-fonte](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_06))

### Comportamento Esperado

Um campo de entrada e um de saída (reusados do Exemplo 5) são exibidos. Quando o usuário digita um termo e pressiona `ENTER`, o nó `google.lua` realiza uma consulta HTTP sobre TCP e exibe o resultado no campo de saída.

### Considerações

O nó `google` expõe as propriedades `search` (entrada) e `result` (saída), conectadas aos nós `input` e `output` por elos `set`/`get`:

```xml
<media id="google" src="google.lua">
  <property name="search"/>
  <property name="result"/>
</media>

<link xconnector="onBeginSet">
  <bind role="onBegin" component="input" interface="select"/>
  <bind role="set" component="google" interface="search">
    <bindParam name="var" value="$get"/>
  </bind>
  <bind role="get" component="input" interface="text"/>
</link>

<link xconnector="onEndAttributionSet">
  <bind role="onEndAttribution" component="google" interface="result"/>
  <bind role="set" component="output" interface="text">
    <bindParam name="var" value="$get"/>
  </bind>
  <bind role="get" component="google" interface="result"/>
</link>
```

Como os eventos da classe `'tcp'` são assíncronos, o exemplo inclui o módulo auxiliar `tcp.lua`, que encapsula conexão, envio, recebimento e desconexão com corrotinas em uma API sequencial (`tcp.execute`, `tcp.connect`, `tcp.send`, `tcp.receive` e `tcp.disconnect`):

```lua
tcp.execute(function()
  tcp.connect('www.google.com.br', 80)
  tcp.send('GET /search?hl=pt-BR&btnI&q=' .. evt.value .. '\r\n\r\n')
  local result = tcp.receive()
  if result then
    result = string.match(result, '<A HREF="http://(.-)">') or 'nao encontrado'
  else
    result = 'error: ' .. tostring(evt.error)
  end
  local outEvt = {
    class = 'ncl',
    type = 'attribution',
    property = 'result',
    value = result,
  }
  outEvt.action = 'start'
  event.post(outEvt)
  outEvt.action = 'stop'
  event.post(outEvt)
  tcp.disconnect()
end)
```
