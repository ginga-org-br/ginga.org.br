---
title: event Module
description: Complete reference for the NCLua event module (ABNT NBR 15606-2), covering ncl, key, user, tcp, http, and si event classes and registration, posting, and timer functions.
---

# `event` Module

The execution model of an NCLua script is event-driven: a Lua script for Digital TV acts as an *event handler* responding to remote control input, NCL document synchronization, timers, and return-channel communication.

During initialization, before entering the event loop, the script must register at least one handler function with [`event.register`](#eventregister). From that point on, every action taken by the application occurs in response to incoming events.

```lua
-- initialization code
function handler(evt)
  -- handler code
end

event.register(handler)
```

While running, an NCLua script can also send events to its environment using [`event.post`](#eventpost) (for example, to signal natural termination, update properties, or transmit network data) or back to itself using the `user` event class.

## Event Classes

An event is a Lua table with a mandatory `class` field identifying the event class:

```lua
{ class = 'key', type = 'press', key = '0' }
```

### `'ncl'` Class

An NCLua script communicates with its enclosing NCL document exclusively through this event class and the links bound to its media node (it cannot directly alter other media nodes in the document).

In links that trigger the NCLua node, the formatter delivers an event describing the requested action to the registered handler:

```xml
<link xconnector="onBeginStart">
  <bind role="onBegin" component="videoId"/>
  <bind role="start" component="luaId"/>
</link>
```

When `videoId` begins, the NCLua script receives:

```lua
{ class = 'ncl', type = 'presentation', action = 'start' }
```

Conversely, in links whose condition depends on the NCLua node:

```xml
<link xconnector="onEndStart">
  <bind role="onEnd" component="luaId"/>
  <bind role="start" component="imageId"/>
</link>
```

Once the NCLua script posts the event below, the link starts `imageId`:

```lua
event.post { class = 'ncl', type = 'presentation', action = 'stop' }
```

The two core types in the `ncl` class are `'presentation'` and `'attribution'` (remote-control selection events are delivered through the [`'key'`](#key-class) class).

#### `'presentation'` Type

Controls presentation of the NCLua node or a specific [&lt;area&gt;](../handbook/area.md) anchor. When `area` (or `label`) is omitted (`nil`), the event refers to the entire node.

- `class`: `'ncl'`
- `type`: `'presentation'`
- `area` / `label`: `[string]` Anchor name associated with the event (optional).
- `action`: `[string]` `'start'`, `'stop'`, `'abort'`, `'pause'`, or `'resume'`.

#### `'attribution'` Type

Controls [&lt;property&gt;](../handbook/property.md) nodes of the NCLua media object using the same state machine as presentation events. A `start` action corresponds to `role="set"` in an NCL link, and `value` is always a `string` (coming from an XML attribute).

NCL node properties have no automatic binding to Lua variables: to update a property, the script must post an attribution event.

```lua
event.post {
  class = 'ncl',
  type = 'attribution',
  property = 'myProp',
  action = 'start',
  value = '10',
}
```

- `class`: `'ncl'`
- `type`: `'attribution'`
- `property` / `name`: `[string]` Property name associated with the event.
- `action`: `[string]` `'start'`, `'stop'`, `'abort'`, `'pause'`, or `'resume'`.
- `value`: `[string]` New value assigned to the property.

### `'key'` Class

Represents remote control input when the NCLua object holds focus. Because the remote control is an input-only device, posting `'key'` events to `'out'` is not meaningful.

```lua
{ class = 'key', type = 'press', key = '0' }
```

- `class`: `'key'`
- `type`: `[string]` `'press'` or `'release'`.
- `key`: `[string]` Key identifier (for example, `'RED'`, `'GREEN'`, `'YELLOW'`, `'BLUE'`, `'CURSOR_UP'`, `'CURSOR_DOWN'`, `'CURSOR_LEFT'`, `'CURSOR_RIGHT'`, `'ENTER'`, `'BACK'`, `'0'`–`'9'`).

### `'user'` Class

Allows applications to define custom internal events. No fields besides `class` are mandated by the specification, and `user` events are posted to `'in'`.

```lua
event.post('in', { class = 'user', data = 'mydata' })
```

### `'tcp'` Class

Provides asynchronous TCP client socket communication over the interactivity return channel.

#### Connect (`connect`)

```lua
event.post {
  class = 'tcp',
  type = 'connect',
  host = '<addr>',
  port = 80,
  timeout = 5000,
}
```

The connection outcome is delivered to a registered event handler (`connection` and `error` are mutually exclusive):

```lua
evt = {
  class = 'tcp',
  type = 'connect',
  host = '<addr>',
  port = 80,
  connection = '<identifier>',
  error = '<err_msg>',
}
```

#### Send and Receive Data (`data`)

Sending data over the return channel:

```lua
event.post {
  class = 'tcp',
  type = 'data',
  connection = '<identifier>',
  value = '<string>',
  timeout = 5000,
}
```

Receiving data (`connection` and `error` are again mutually exclusive):

```lua
evt = {
  class = 'tcp',
  type = 'data',
  value = '<string>',
  connection = '<identifier>',
  error = '<err_msg>',
}
```

#### Disconnect (`disconnect`)

```lua
event.post {
  class = 'tcp',
  type = 'disconnect',
  connection = '<identifier>',
}
```

### Additional Classes (`'http'` and `'si'`)

In newer revisions of the specification (ABNT NBR 15606-2 / NCL 3.1+), the `event` module also defines:

- **`'http'`**: Asynchronous HTTP/HTTPS requests and responses (`type = 'response'`, `method`, `url`, `headers`, `body`, `code`, `error`).
- **`'si'`**: Broadcast Service Information (SI/PSI) notifications (`type`, `section`, `pid`, `data`) when supported by the receiver.

## Functions

| Function | Signature | Description |
| :--- | :--- | :--- |
| [`event.register`](#eventregister) | `event.register([pos,] f [, class, ...])` | Registers handler `f` to receive events, optionally at index `pos` and filtered by event class. |
| [`event.unregister`](#eventunregister) | `event.unregister(f)` | Removes `f` from the event dispatch list. |
| [`event.post`](#eventpost) | `event.post([dst,] evt)` | Posts event table `evt` to `'out'` (NCL formatter, default) or `'in'` (internal queue). |
| [`event.timer`](#eventtimer) | `event.timer(time, f)` | Schedules `f()` to run after `time` milliseconds and returns a cancel function. |
| [`event.uptime`](#eventuptime) | `event.uptime()` | Returns elapsed time in milliseconds since the NCLua application started. |

### `event.register`

```lua
event.register([pos,] f [, class, ...])
```

Registers `f` as an event handler.

- `pos` (`[number]`, optional): Insertion index in the handler list. When omitted, the handler is appended at the end.
- `f` (`[function]`): Handler with signature `function f(evt)` that may return `true` to indicate the event was handled and stop propagation to subsequent handlers.
- `class, ...` (optional): Event class and field filters (for example, `event.register(onKey, 'key')`).

The NCL formatter delivers events in registration order until a handler returns `true`. Handlers should return quickly because no other events are dispatched while a handler is executing.

### `event.unregister`

```lua
event.unregister(f)
```

Unregisters handler `f` so subsequent events are no longer delivered to it.

- `f` (`[function]`): Previously registered handler function.

### `event.post`

```lua
sent, err_msg = event.post([dst,] evt)
```

Posts event table `evt`.

- `dst` (`[string]`, optional): Destination: `'in'` (current application queue) or `'out'` (NCL formatter, default when omitted).
- `evt` (`[table]`): Event table to post.

Returns:

- `sent` (`[boolean]`): Whether the event was posted successfully.
- `err_msg` (`[string]`): Error message on failure.

### `event.timer`

```lua
unreg = event.timer(time, f)
```

Creates a one-shot timer that expires after `time` milliseconds and invokes `f()`.

- `time` (`[number]`): Delay in milliseconds. `0` is valid and schedules `f` to run as soon as possible (never synchronously inside a running handler).
- `f` (`[function]`): Callback with no parameters (`function() end`), which should also return quickly.

Returns:

- `unreg` (`[function]`): Function that cancels the timer when called.

### `event.uptime`

```lua
ms = event.uptime()
```

Returns the number of milliseconds elapsed since the NCLua script started.
