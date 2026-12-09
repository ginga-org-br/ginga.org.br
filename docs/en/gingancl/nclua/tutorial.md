---
title: NCLua Tutorial
description: Step-by-step NCLua tutorial with six practical examples covering the execution model, properties, remote control input, canvas graphics, animations, and TCP connections.
---

# NCLua Tutorial

*By Francisco Sant'Anna (UERJ)*

This tutorial is the starting point for developers building interactive Digital TV applications that use Lua as a scripting language inside NCL documents (*NCLua scripts*).

Recommended prerequisites:

- NCL language fundamentals (see the [Ginga-NCL Overview](../index.md)).
- Basic programming logic.
- Lua language basics (can be studied alongside this tutorial via [Lua Documentation](index.md#lua-documentation)).

## Example 1: Execution Model

**Objective:** Demonstrate NCLua's event-driven execution model.

**Download:** [exemplo_01.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_01.zip) ([source code](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_01))

### Expected Behavior

When the NCL document starts, three NCLua nodes are launched:

- The first is an empty script (no code and no registered event handler).
- The second registers an event handler that immediately signals natural termination upon receiving `start`.
- The third registers an event handler that sets a 3-second timer and signals natural termination when it expires.

Each NCLua node is paired with a green button (shown while running) and a red button (shown when finished):

- The first NCLua never ends, so its green button stays visible indefinitely.
- The second finishes immediately, switching to its red button.
- The third shows its green button for 3 seconds, then switches to red.

### Walkthrough

An NCLua script only executes from an NCL document and follows the same lifecycle as any other media object:

```xml
<port id="entryPoint" component="lua1"/>
<link xconnector="onBeginStart">
  <bind role="onBegin" component="lua1"/>
  <bind role="start" component="lua2"/>
  <bind role="start" component="lua3"/>
</link>
```

NCL links operate causally on top of the event state machine:

![](/assets/nclua/state.png){ style="display: block; margin: 1rem auto; max-width: 480px; width: 100%; background: #ffffff; padding: 0.5rem; border-radius: 8px;" }

- **Conditions** are passive: the formatter waits for a transition (such as a spontaneous transition sent in the **NCLua -> formatter** direction).
- **Actions** are active: the formatter commands a transition on the media object (**formatter -> NCLua**).

Through the [`event` module](event.md), every NCLua script registers a handler that receives event tables such as:

```lua
evt = {
  class = 'ncl',
  type = 'presentation',
  action = 'start',
}
```

To signal natural termination back to the formatter (**NCLua -> formatter**), the script calls `event.post`:

```lua
event.post {
  class = 'ncl',
  type = 'presentation',
  action = 'stop',
}
```

#### First NCLua (`1.lua`)

```lua
-- empty
```

Because no handler is registered, the script never signals natural termination and the first green button stays on screen.

#### Second NCLua (`2.lua`)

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

As soon as the initial `start` event arrives, the script signals natural termination.

#### Third NCLua (`3.lua`)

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

Upon receiving `start`, it schedules a 3000 ms timer that signals termination on expiry. All top-level script code runs solely as initialization before any event arrives; actions tied to `start` belong inside the event handler.

### Exercises (Example 1)

- Use `explicitDur` to force termination of the first NCLua node and end the presentation.
- Replace the first NCLua with a copy of the third and build an NCL loop alternating execution between the two.

## Example 2: Click Counter

**Objectives:** Show how Lua extends NCL with procedural computation and introduce attribution (`property`) events in the NCL-Lua bridge.

**Download:** [exemplo_02.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_02.zip) ([source code](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_02))

### Expected Behavior

A *Click It* button appears at four different moments. If the viewer selects it at least three times, *You win* is displayed at the end; otherwise *You lose* is shown.

### Walkthrough

NCL is declarative and focuses on media synchronization rather than arithmetic expressions. With Lua, declare `inc` and `counter` properties on the NCLua node:

```xml
<media id="clicks" src="clicks.lua">
  <property name="inc"/>
  <property name="counter"/>
</media>
```

Selecting the button stops it and sets `inc` to `1`:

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

At the end of the presentation, a link tests whether `counter >= 3`:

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

The `set` action arrives in Lua as an `attribution` event with `action = 'start'` (see [`'ncl'` class](event.md#ncl-class)). Because node properties are managed by the NCL formatter, the script posts attribution events to update `counter`:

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

### Exercises (Example 2)

- Try implementing the same counter purely in NCL.
- Increase the increment value for buttons displayed later in the presentation.

## Example 3: Graphics and Remote Control

**Objectives:** Introduce the [`'key'`](event.md#key-class) event class and the [`canvas`](canvas.md) graphics module.

**Download:** [exemplo_03.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_03.zip) ([source code](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_03))

### Expected Behavior

A simple game where the viewer moves a monkey with the remote control arrows toward a banana; upon collision, the document displays a victory button.

### Walkthrough

Communication with NCL happens only at startup (`<port>`) and when the `fim` anchor is signaled:

```xml
<port id="entryPoint" component="lua"/>
<link xconnector="onBeginStart">
  <bind role="onBegin" component="lua" interface="fim"/>
  <bind role="start" component="win"/>
</link>
```

In Lua, [`canvas:new`](canvas.md#canvasnew) loads sprites and stores each entity's image, position, and dimensions in a table:

```lua
local img = canvas:new('monkey.png')
local dx, dy = img:attrSize()
local monkey = { img = img, x = 10, y = 10, dx = dx, dy = dy }
```

The `redraw` function clears the background with [`canvas:drawRect`](canvas.md#canvasdrawrect), composites sprites with [`canvas:compose`](canvas.md#canvascompose), and flushes with [`canvas:flush`](canvas.md#canvasflush):

```lua
function redraw()
  canvas:attrColor('black')
  canvas:drawRect('fill', 0, 0, canvas:attrSize())
  canvas:compose(banana.x, banana.y, banana.img)
  canvas:compose(monkey.x, monkey.y, monkey.img)
  canvas:flush()
end
```

The event handler filters directional key presses (`evt.class == 'key'` and `evt.type == 'press'`):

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

When `collide(monkey, banana)` returns `true`, the script signals the `fim` anchor and ignores further input:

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

### Exercises (Example 3)

- Add a barrier to the scene that the monkey cannot cross.
- Ignore subsequent input after `fim` using a `pause` action triggered by NCL.

## Example 4: Animations

**Objective:** Demonstrate the [`'user'`](event.md#user-class) event class, [`event.uptime`](event.md#eventuptime), and [`canvas:attrCrop`](canvas.md#canvasattrcrop) to drive animations without blocking the event loop.

**Download:** [exemplo_04.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_04.zip) ([source code](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_04))

### Expected Behavior

An animated runner crosses the screen from the starting line to the finish line.

### Walkthrough

NCLua does not provide multithreading, and a tight loop inside a handler would block all other events. Instead, the handler feeds itself internal `user` events carrying the previous timestamp from `event.uptime()`:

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

The `redraw` function crops one of the two frames from the sprite strip using [`canvas:attrCrop`](canvas.md#canvasattrcrop) before compositing:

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

### Exercises (Example 4)

- Add a third frame to the sprite strip for smoother motion.
- Add a second runner with randomized speed and notify NCL of the winner.
- Rewrite the animation loop using Lua coroutines.

## Example 5: Passing Values

**Objective:** Pass property values between reusable black-box NCLua nodes.

**Download:** [exemplo_05.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_05.zip) ([source code](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_05))

### Expected Behavior

One input field (`input.lua`) and two output fields (`output.lua`) appear on screen. As the viewer types, `output1` updates live; pressing `ENTER` copies the current value to `output2`.

### Walkthrough

The NCL author only needs to know each component's property and anchor interface:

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

A `role="get"` bind reads `input`'s `text` property into `$get` so the `set` bind can copy it to each output node:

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

## Example 6: TCP Connections

**Objective:** Introduce the [`'tcp'`](event.md#tcp-class) event class over the return channel.

**Download:** [exemplo_06.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_06.zip) ([source code](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_06))

### Expected Behavior

An input field and an output field (reused from Example 5) are displayed. When the viewer types a query and presses `ENTER`, `google.lua` sends an HTTP request over TCP and displays the result in the output field.

### Walkthrough

The `google` node exposes `search` (input) and `result` (output) properties wired to `input` and `output` via `set`/`get` links:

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

Because `'tcp'` events are asynchronous, the example ships with a helper module `tcp.lua` that wraps connect, send, receive, and disconnect using coroutines into a sequential API (`tcp.execute`, `tcp.connect`, `tcp.send`, `tcp.receive`, and `tcp.disconnect`):

```lua
tcp.execute(function()
  tcp.connect('www.google.com.br', 80)
  tcp.send('GET /search?hl=pt-BR&btnI&q=' .. evt.value .. '\r\n\r\n')
  local result = tcp.receive()
  if result then
    result = string.match(result, '<A HREF="http://(.-)">') or 'not found'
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
