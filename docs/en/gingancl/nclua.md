---
title: NCLua Scripting & API Reference
description: Complete reference for NCLua (ABNT NBR 15606-2 and ITU-T H.761), covering the NCL-Lua event bridge, event module, canvas drawing API, and settings table.
---

# NCLua Scripting and API Reference

Explore the NCLua interactive examples below, including **GingaHero** (a rhythm guitar game built with NCL and Lua):

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="NCLua Ginga Playground examples">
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

**NCLua** is the standardized Lua procedural scripting environment for Ginga-NCL defined in **ABNT NBR 15606-2** and **ITU-T H.761**. It enables imperative logic, custom 2D graphics, network communication, and interactive state management inside declarative NCL presentations.

## Declaring NCLua in NCL

An NCLua script is declared as a [&lt;media&gt;](handbook/media.md) object referencing a `.lua` file (`type="application/x-ginga-NCLua"`). Communication with the enclosing NCL document happens through [&lt;area&gt;](handbook/area.md) anchors (presentation events) and [&lt;property&gt;](handbook/property.md) nodes (attribution events).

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

When the NCL formatter starts `mScript`, the NCLua runtime loads `app.lua`, initializes the global `canvas`, `event`, and `settings` modules, and begins dispatching events to registered Lua handlers.

## The `event` Module

The `event` module implements an asynchronous event loop bridging the NCL formatter, remote control input, timers, and network sockets.

### Module Functions

| Function | Signature | Description |
| :--- | :--- | :--- |
| `event.register` | `event.register([pos,] func [, class, ...])` | Registers a handler function `func(evt)` to receive incoming events, optionally inserted at index `pos` and filtered by `class` and class-specific fields. |
| `event.unregister` | `event.unregister(func)` | Removes a previously registered handler function from the dispatch list. |
| `event.post` | `event.post([dst,] evt)` | Posts an event table `evt` to the NCL formatter (`dst = 'out'`, default) or back into the script's own input queue (`dst = 'in'`). |
| `event.timer` | `event.timer(time, func)` | Schedules `func()` to execute once after `time` milliseconds; returns a cancel function. |
| `event.uptime` | `event.uptime()` | Returns the elapsed time in milliseconds since the NCLua script started. |

### Standard Event Classes

| Class | Key Fields | Description |
| :--- | :--- | :--- |
| `ncl` | `type` (`presentation`, `attribution`, `selection`), `action` (`start`, `stop`, `pause`, `resume`, `abort`), `label`, `name`, `value` | Bridges NCL [&lt;area&gt;](handbook/area.md) and [&lt;property&gt;](handbook/property.md) events between the declarative document and Lua. |
| `key` | `type` (`press`, `release`), `key` (`RED`, `GREEN`, `YELLOW`, `BLUE`, `CURSOR_UP`, `CURSOR_DOWN`, `CURSOR_LEFT`, `CURSOR_RIGHT`, `ENTER`, `BACK`, `0`–`9`) | Delivers remote control key presses and releases when the NCLua media object holds focus. |
| `tcp` | `type` (`connect`, `disconnect`, `data`), `host`, `port`, `connection`, `value`, `error` | Provides asynchronous TCP client socket connectivity over the return channel. |
| `http` | `type` (`response`), `method`, `url`, `headers`, `body`, `code`, `error` | Sends and receives asynchronous HTTP/HTTPS requests (ABNT NBR 15606-2 / NCL 3.1+). |
| `user` | Custom fields defined by the application | Allows internal event signaling between Lua modules via `event.post('in', { class = 'user', ... })`. |
| `si` | `type`, `section`, `pid`, `data` | Delivers broadcast Service Information (SI) and PSI metadata notifications when supported by the receiver. |

### Handling NCL and Key Events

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

## The `canvas` Module

The global `canvas` object represents the drawing surface allocated to the NCLua [&lt;media&gt;](handbook/media.md) [&lt;region&gt;](handbook/region.md). Drawing operations accumulate on an off-screen buffer until `canvas:flush()` commits them to the display plane.

### Canvas Methods

| Method | Signature | Description |
| :--- | :--- | :--- |
| `canvas:new` | `canvas:new(img_path)` or `canvas:new(w, h)` | Creates a new off-screen canvas loaded from an image path or initialized with width `w` and height `h`. |
| `canvas:attrSize` | `w, h = canvas:attrSize()` | Returns the width and height of the canvas in pixels. |
| `canvas:attrColor` | `canvas:attrColor(r, g, b, a)` or `canvas:attrColor(name)` | Gets or sets the active RGBA drawing color (`0`–`255`) or named color string (e.g., `'white'`, `'blue'`). |
| `canvas:attrFont` | `canvas:attrFont(face, size [, style])` | Gets or sets the font family (e.g., `'Tiresias'`), point size, and optional style (`'bold'`, `'italic'`, `'bold-italic'`). |
| `canvas:drawRect` | `canvas:drawRect(mode, x, y, w, h)` | Draws a rectangle using `mode` `'fill'` or `'frame'` at `(x, y)` with size `(w, h)`. |
| `canvas:drawText` | `canvas:drawText(x, y, text)` | Renders `text` starting at `(x, y)` using the active color and font. |
| `canvas:compose` | `canvas:compose(x, y, src [, sx, sy, sw, sh])` | Composes another canvas `src` (or a cropped sub-rectangle) onto the target canvas at `(x, y)`. |
| `canvas:clear` | `canvas:clear([x, y, w, h])` | Clears the full canvas or specified rectangle with the current active color. |
| `canvas:flush` | `canvas:flush()` | Flushes pending drawing operations to the receiver graphics plane. |

### Drawing an Interactive Banner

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

redraw('Press RED to interact')

event.timer(5000, function()
  redraw('Uptime: ' .. tostring(event.uptime()) .. ' ms')
end)
```

## The `settings` Table

The global `settings` table provides direct Lua access to the NCL reserved environment properties declared in `application/x-ginga-settings` media nodes (see [&lt;property&gt;](handbook/property.md)).

| Namespace | Example Properties | Description |
| :--- | :--- | :--- |
| `system.*` | `system.language`, `system.caption`, `system.subtitle`, `system.screenSize`, `system.returnBitRate`, `system.GingaNCL.version` | Read-only receiver capabilities, display geometry, accessibility settings, and runtime version metadata. |
| `service.*` | `service.currentFocus`, `service.currentKeyMaster` | Interactive focus index and active key-master node receiving remote control events. |
| `user.*` | `user.age`, `user.location`, `user.genre` | Viewer profile properties configured on the receiver (subject to user privacy permissions). |
| `channel.*` | `channel.keyCapture`, `channel.virtualKeyboard` | Channel-scoped interaction settings controlling which remote control key groups are captured by the application. |
| `default.*` | `default.focusBorderColor`, `default.focusBorderWidth`, `default.selBorderColor` | Default visual styling applied to focused and selected interactive media nodes. |

```lua
local lang = settings.system.language or 'pt'
local currentFocus = settings.service.currentFocus
```

## Further Reading

- **[GingaHero](https://github.com/ginga-org-br/ginga-ncl-apps-community/tree/main/ginga-hero)** full NCL + Lua source code (`main.ncl`, `frame/hero.lua`, `frame/menu.lua`, `frame/engine.lua`, `frame/musica.lua`).
- [Ginga-NCL Overview](index.md) and PUC-Rio Technical Report *Part 10: Imperative Objects in NCL (The NCLua Scripting Language)*.
- [&lt;media&gt;](handbook/media.md), [&lt;area&gt;](handbook/area.md), and [&lt;property&gt;](handbook/property.md) handbook references.
- [ABNT NBR 15606-2 Standards](../standards.md).
