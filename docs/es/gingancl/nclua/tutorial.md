---
title: Tutorial de NCLua
description: Tutorial paso a paso de NCLua con seis ejemplos prácticos sobre modelo de ejecución, propiedades, control remoto, gráficos canvas, animaciones y conexiones TCP.
---

# Tutorial de NCLua

*Por Francisco Sant'Anna (UERJ)*

Este tutorial es el punto de partida para desarrollar aplicaciones interactivas de TV Digital que utilizan Lua como lenguaje de *script* dentro de documentos NCL (*scripts NCLua*).

Requisitos recomendados:

- Fundamentos de NCL (véase la [Descripción General de Ginga-NCL](../index.md)).
- Nociones básicas de lógica de programación.
- Fundamentos de Lua (puede estudiarse en paralelo con la [Documentación de Lua](index.md#documentacion-de-lua)).

## Ejemplo 1: Modelo de Ejecución

**Objetivo:** Mostrar el modelo de ejecución orientado a eventos de NCLua.

**Descarga:** [exemplo_01.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_01.zip) ([código fuente](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_01))

### Comportamiento Esperado

Al iniciar el documento NCL, se ejecutan tres nodos NCLua:

- El primero es un script vacío (sin código ni manejador de eventos).
- El segundo registra un manejador que señala su finalización natural de inmediato al recibir `start`.
- El tercero registra un manejador que crea un temporizador de 3 segundos y señala su finalización natural al expirar.

Cada nodo NCLua se asocia con un botón verde (visible durante la ejecución) y un botón rojo (visible al finalizar):

- El primer NCLua nunca termina y su botón verde permanece visible indefinidamente.
- El segundo termina de inmediato y muestra su botón rojo.
- El tercero muestra el botón verde durante 3 segundos y luego cambia a rojo.

### Consideraciones

Un NCLua solo se ejecuta desde un documento NCL y sigue el mismo ciclo de vida que cualquier otro objeto de medios:

```xml
<port id="entryPoint" component="lua1"/>
<link xconnector="onBeginStart">
  <bind role="onBegin" component="lua1"/>
  <bind role="start" component="lua2"/>
  <bind role="start" component="lua3"/>
</link>
```

Los enlaces NCL operan causalmente sobre la máquina de estados de eventos:

![](/assets/nclua/state.png){ style="display: block; margin: 1rem auto; max-width: 480px; width: 100%; background: #ffffff; padding: 0.5rem; border-radius: 8px;" }

- Las **condiciones** son pasivas: el formateador aguarda la transición (por ejemplo, una transición espontánea enviada en sentido **NCLua -> formateador**).
- Las **acciones** son activas: el formateador ordena una transición en el objeto de medios (**formateador -> NCLua**).

Mediante el [módulo `event`](event.md), todo NCLua registra una función manejadora que recibe eventos como:

```lua
evt = {
  class = 'ncl',
  type = 'presentation',
  action = 'start',
}
```

Para notificar su finalización natural al formateador (**NCLua -> formateador**), el script llama a `event.post`:

```lua
event.post {
  class = 'ncl',
  type = 'presentation',
  action = 'stop',
}
```

#### Primer NCLua (`1.lua`)

```lua
-- vacío
```

Al no registrarse ningún manejador, el script nunca señala su finalización natural y el primer botón verde permanece visible.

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

Al recibir el evento inicial `start`, el script señala inmediatamente su fin natural.

#### Tercer NCLua (`3.lua`)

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

Al recibir `start`, programa un temporizador de 3000 ms que señala el fin al expirar. El código fuera del manejador es únicamente de inicialización antes de recibir eventos; las acciones ligadas a `start` deben ubicarse dentro del manejador.

### Ejercicios (Ejemplo 1)

- Use `explicitDur` para forzar la finalización del primer NCLua y concluir la presentación.
- Sustituya el primer NCLua por una copia del tercero y cree un bucle en NCL alternando ambos nodos.

## Ejemplo 2: Contador de Clics

**Objetivos:** Mostrar cómo Lua extiende NCL con procesamiento procedimental e introducir eventos de atribución (`property`) en la integración NCL-Lua.

**Descarga:** [exemplo_02.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_02.zip) ([código fuente](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_02))

### Comportamiento Esperado

El botón *Click It* aparece en cuatro momentos distintos. Si el usuario lo selecciona al menos tres veces, al final se muestra *You win*; en caso contrario, se muestra *You lose*.

### Consideraciones

NCL es declarativo y se centra en la sincronización sin primitivas aritméticas. Con Lua, basta declarar las propiedades `inc` y `counter` en el nodo NCLua:

```xml
<media id="clicks" src="clicks.lua">
  <property name="inc"/>
  <property name="counter"/>
</media>
```

Al seleccionar el botón, un enlace lo detiene y aplica `set` en `inc` con valor `1`:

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

Al final de la presentación, un enlace evalúa si `counter >= 3`:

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

La acción `set` llega a Lua como un evento `attribution` con `action = 'start'` (véase [clase `'ncl'`](event.md#clase-ncl)). Como las propiedades son gestionadas por el formateador NCL, el script debe notificar la actualización de `counter`:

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

### Ejercicios (Ejemplo 2)

- Intente implementar el mismo contador únicamente en NCL puro.
- Incremente el valor sumado al contador para botones mostrados más tarde en la presentación.

## Ejemplo 3: Gráficos y Control Remoto

**Objetivos:** Introducir la clase de eventos [`'key'`](event.md#clase-key) y el módulo gráfico [`canvas`](canvas.md).

**Descarga:** [exemplo_03.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_03.zip) ([código fuente](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_03))

### Comportamiento Esperado

Un juego sencillo en el que el usuario mueve un mono con las flechas del control remoto hasta alcanzar una banana; al colisionar, el documento muestra el botón de victoria.

### Consideraciones

La comunicación con el documento NCL ocurre solo al inicio (`<port>`) y al activar el ancla `fim`:

```xml
<port id="entryPoint" component="lua"/>
<link xconnector="onBeginStart">
  <bind role="onBegin" component="lua" interface="fim"/>
  <bind role="start" component="win"/>
</link>
```

En Lua, [`canvas:new`](canvas.md#canvasnew) carga las imágenes y almacena imagen, posición y tamaño en tablas Lua:

```lua
local img = canvas:new('monkey.png')
local dx, dy = img:attrSize()
local monkey = { img = img, x = 10, y = 10, dx = dx, dy = dy }
```

La función `redraw` limpia el fondo con [`canvas:drawRect`](canvas.md#canvasdrawrect), compone los sprites con [`canvas:compose`](canvas.md#canvascompose) y actualiza la pantalla con [`canvas:flush`](canvas.md#canvasflush):

```lua
function redraw()
  canvas:attrColor('black')
  canvas:drawRect('fill', 0, 0, canvas:attrSize())
  canvas:compose(banana.x, banana.y, banana.img)
  canvas:compose(monkey.x, monkey.y, monkey.img)
  canvas:flush()
end
```

El manejador filtra pulsaciones de teclas direccionales (`evt.class == 'key'` y `evt.type == 'press'`):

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

Al detectar colisión (`collide(monkey, banana)`), el NCLua dispara el ancla `fim` e ignora eventos posteriores:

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

### Ejercicios (Ejemplo 3)

- Incluya una barrera en la escena que el mono no pueda atravesar.
- Tras disparar el ancla `fim`, ignore eventos futuros mediante una acción `pause` ordenada desde NCL.

## Ejemplo 4: Animaciones

**Objetivo:** Ejemplificar el uso de la clase [`'user'`](event.md#clase-user), [`event.uptime`](event.md#eventuptime) y [`canvas:attrCrop`](canvas.md#canvasattrcrop) para crear animaciones sin bloquear el bucle de eventos.

**Descarga:** [exemplo_04.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_04.zip) ([código fuente](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_04))

### Comportamiento Esperado

Un corredor animado atraviesa la pantalla desde la línea de salida hasta la línea de meta.

### Consideraciones

NCLua no soporta *multi-threading* y un bucle dentro del manejador bloquearía los demás eventos. La solución consiste en realimentar el manejador publicando eventos internos `user` con el tiempo anterior obtenido mediante `event.uptime()`:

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

La función `redraw` recorta uno de los dos cuadros de la tira de sprites mediante [`canvas:attrCrop`](canvas.md#canvasattrcrop) antes de componerlo:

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

### Ejercicios (Ejemplo 4)

- Añada un tercer cuadro a la imagen del corredor para suavizar el movimiento.
- Agregue un segundo corredor con velocidad aleatoria y notifique a NCL el ganador.
- Reescriba el ciclo de animación utilizando corrutinas de Lua.

## Ejemplo 5: Paso de Valores

**Objetivo:** Explorar el paso de valores de propiedades entre nodos NCLua reutilizables (caja negra).

**Descarga:** [exemplo_05.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_05.zip) ([código fuente](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_05))

### Comportamiento Esperado

Se muestran un campo de entrada (`input.lua`) y dos campos de salida (`output.lua`). Mientras el usuario escribe, `output1` se actualiza en tiempo real; al presionar `ENTER`, el valor se copia en `output2`.

### Consideraciones

El autor del documento NCL solo necesita conocer la interfaz de propiedades y anclas de cada componente:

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

El enlace con `role="get"` consulta la propiedad `text` de `input` y la expone en `$get` para los enlaces `set`:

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

## Ejemplo 6: Conexiones TCP

**Objetivo:** Introducir el uso de la clase de eventos [`'tcp'`](event.md#clase-tcp) sobre el canal de retorno.

**Descarga:** [exemplo_06.zip](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/releases/latest/download/exemplo_06.zip) ([código fuente](https://github.com/ginga-org-br/tutorial-nclua-fsantanna/tree/main/exemplo_06))

### Comportamiento Esperado

Se muestran un campo de entrada y uno de salida (reutilizados del Ejemplo 5). Cuando el usuario introduce un término y presiona `ENTER`, `google.lua` realiza una consulta HTTP sobre TCP y muestra el resultado en el campo de salida.

### Consideraciones

El nodo `google` expone las propiedades `search` (entrada) y `result` (salida), conectadas a `input` y `output` mediante enlaces `set`/`get`:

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

Como los eventos de la clase `'tcp'` son asíncronos, el ejemplo incluye el módulo auxiliar `tcp.lua`, que encapsula conexión, envío, recepción y desconexión con corrutinas en una API secuencial (`tcp.execute`, `tcp.connect`, `tcp.send`, `tcp.receive` y `tcp.disconnect`):

```lua
tcp.execute(function()
  tcp.connect('www.google.com.br', 80)
  tcp.send('GET /search?hl=pt-BR&btnI&q=' .. evt.value .. '\r\n\r\n')
  local result = tcp.receive()
  if result then
    result = string.match(result, '<A HREF="http://(.-)">') or 'no encontrado'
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
