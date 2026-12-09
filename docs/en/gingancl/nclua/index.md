---
title: NCLua Scripting & API Reference
description: Complete NCLua documentation (ABNT NBR 15606-2 and ITU-T H.761), covering the overview, event and canvas modules, settings table, and step-by-step tutorial.
---

# NCLua

**NCLua** is the standardized Lua procedural scripting environment for Ginga-NCL defined in **ABNT NBR 15606-2** and **ITU-T H.761**. It enables imperative logic, custom 2D graphics, network communication, and interactive state management inside declarative NCL presentations.

## Interactive Examples

Explore the interactive NCLua examples below in the Ginga Playground:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="NCLua Ginga Playground examples">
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

## Declaring NCLua in NCL

An NCLua script is declared as a [&lt;media&gt;](../handbook/media.md) object referencing a `.lua` file (`type="application/x-ginga-NCLua"`). Communication with the enclosing NCL document happens through [&lt;area&gt;](../handbook/area.md) anchors (presentation events) and [&lt;property&gt;](../handbook/property.md) nodes (attribution events).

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

When the NCL formatter starts `mScript`, the NCLua runtime loads `app.lua`, initializes the global `canvas`, `event`, `persistent`, and `settings` modules, and begins dispatching events to registered Lua handlers.

## API Design Principles

A common trait of the NCLua modules is minimalism: rather than imposing a rigid application framework or trying to cover every high-level pattern, they expose direct low-level primitives:

- Avoids locking application authors into a single paradigm that may age as standards and markets evolve.
- Keeps the specification small, concise, and easy to learn (around 30 functions and types).
- Maps nearly 1:1 onto the underlying middleware implementation, leaving little room for non-standard behavior.
- Encourages portable frameworks and game engines built on top of the same core API.
- Supports building custom players and portable applications across set-top boxes.

## The `settings` Table

The global `settings` table provides direct Lua access to the NCL reserved environment properties declared in `application/x-ginga-settings` media nodes (see [&lt;property&gt;](../handbook/property.md)).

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

## Lua Documentation

Recommended resources for learning Lua alongside NCLua:

- **[Lua 5.1 Reference Manual](https://www.lua.org/manual/5.1/)**: Official language reference covering basic types, expressions, control structures, the standard library, environments, and coroutines.
- **[Programming in Lua (PiL)](https://www.lua.org/pil/)**: Written by Roberto Ierusalimschy, creator of Lua; combines thorough coverage with an accessible, didactic style for all skill levels.
- **[Lua Wiki](http://lua-users.org/wiki/)**: Community-maintained repository of Lua knowledge and idioms.
- **[Lua Mailing List (lua-l)](https://www.lua.org/lua-l.html)**: Official discussion list with active participation from Lua's core developers and experts.

## References

- Luiz Fernando Gomes Soares, Marcelo Ferreira Moreno, and Francisco Sant'Anna. [Relating declarative hypermedia objects and imperative objects through the NCL glue language](https://dl.acm.org/doi/10.1145/1600193.1600243). *Proceedings of the 9th ACM Symposium on Document Engineering* (DocEng '09), 2009.
