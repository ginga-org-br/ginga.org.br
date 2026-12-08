---
title: Referencia de Scripting y APIs NCLua
description: Referencia completa de NCLua (ABNT NBR 15606-2 y UIT-T H.761), cubriendo el puente de eventos NCL-Lua, el módulo event, la API gráfica canvas y la tabla settings.
---

# Referencia de Scripting y APIs NCLua

Explore los ejemplos interactivos de NCLua a continuación, incluido **GingaHero** (un juego rítmico de guitarra desarrollado con NCL y Lua):

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos NCLua de Ginga Playground">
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

**NCLua** es el entorno estandarizado de scripting procedimental en Lua de Ginga-NCL, definido en **ABNT NBR 15606-2** y **UIT-T H.761**. Permite incorporar lógica imperativa, gráficos 2D personalizados, comunicación de red y gestión interactiva de estado dentro de presentaciones declarativas NCL.

## Declaración de NCLua en NCL

Un script NCLua se declara como un objeto [&lt;media&gt;](handbook/media.md) que referencia un archivo `.lua` (`type="application/x-ginga-NCLua"`). La comunicación con el documento NCL contenedor se realiza mediante anclas [&lt;area&gt;](handbook/area.md) (eventos de presentación) y nodos [&lt;property&gt;](handbook/property.md) (eventos de atribución).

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

Cuando el formateador NCL inicia `mScript`, el entorno NCLua carga `app.lua`, inicializa los módulos globales `canvas`, `event` y `settings`, y comienza a despachar eventos a los manejadores Lua registrados.

## El Módulo `event`

El módulo `event` implementa un bucle de eventos asíncrono que conecta el formateador NCL, la entrada del control remoto, los temporizadores y los sockets de red.

### Funciones del Módulo

| Función | Firma | Descripción |
| :--- | :--- | :--- |
| `event.register` | `event.register([pos,] func [, class, ...])` | Registra una función manejadora `func(evt)` para recibir eventos, opcionalmente en la posición `pos` y filtrada por `class` y campos específicos de la clase. |
| `event.unregister` | `event.unregister(func)` | Elimina una función manejadora registrada previamente de la lista de despacho. |
| `event.post` | `event.post([dst,] evt)` | Publica una tabla de evento `evt` hacia el formateador NCL (`dst = 'out'`, por defecto) o hacia la cola de entrada del propio script (`dst = 'in'`). |
| `event.timer` | `event.timer(time, func)` | Programa la ejecución única de `func()` tras `time` milisegundos; devuelve una función para cancelar el temporizador. |
| `event.uptime` | `event.uptime()` | Devuelve el tiempo transcurrido en milisegundos desde el inicio del script NCLua. |

### Clases de Eventos Estándar

| Clase | Campos Principales | Descripción |
| :--- | :--- | :--- |
| `ncl` | `type` (`presentation`, `attribution`, `selection`), `action` (`start`, `stop`, `pause`, `resume`, `abort`), `label`, `name`, `value` | Conecta eventos de [&lt;area&gt;](handbook/area.md) y [&lt;property&gt;](handbook/property.md) entre el documento declarativo NCL y el código Lua. |
| `key` | `type` (`press`, `release`), `key` (`RED`, `GREEN`, `YELLOW`, `BLUE`, `CURSOR_UP`, `CURSOR_DOWN`, `CURSOR_LEFT`, `CURSOR_RIGHT`, `ENTER`, `BACK`, `0`–`9`) | Entrega eventos de pulsación y liberación de teclas del control remoto cuando el objeto NCLua tiene el foco. |
| `tcp` | `type` (`connect`, `disconnect`, `data`), `host`, `port`, `connection`, `value`, `error` | Proporciona conectividad de sockets TCP cliente asíncronos mediante el canal de retorno. |
| `http` | `type` (`response`), `method`, `url`, `headers`, `body`, `code`, `error` | Envía y recibe solicitudes HTTP/HTTPS asíncronas (ABNT NBR 15606-2 / NCL 3.1+). |
| `user` | Campos personalizados definidos por la aplicación | Permite la señalización interna entre módulos Lua mediante `event.post('in', { class = 'user', ... })`. |
| `si` | `type`, `section`, `pid`, `data` | Entrega notificaciones de Información de Servicio (SI) y PSI de radiodifusión cuando el receptor lo soporta. |

### Manejo de Eventos NCL y de Teclado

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

## El Módulo `canvas`

El objeto global `canvas` representa la superficie de dibujo asignada a la [&lt;region&gt;](handbook/region.md) del elemento [&lt;media&gt;](handbook/media.md) NCLua. Las operaciones gráficas se acumulan en un búfer fuera de pantalla hasta que `canvas:flush()` las vuelca al plano gráfico.

### Métodos de Canvas

| Método | Firma | Descripción |
| :--- | :--- | :--- |
| `canvas:new` | `canvas:new(img_path)` o `canvas:new(w, h)` | Crea un nuevo lienzo fuera de pantalla cargado desde una imagen o inicializado con ancho `w` y alto `h`. |
| `canvas:attrSize` | `w, h = canvas:attrSize()` | Devuelve el ancho y el alto del lienzo en píxeles. |
| `canvas:attrColor` | `canvas:attrColor(r, g, b, a)` o `canvas:attrColor(name)` | Consulta o establece el color activo de dibujo en RGBA (`0`–`255`) o por nombre (por ejemplo, `'white'`, `'blue'`). |
| `canvas:attrFont` | `canvas:attrFont(face, size [, style])` | Consulta o establece la familia tipográfica (por ejemplo, `'Tiresias'`), tamaño en puntos y estilo opcional (`'bold'`, `'italic'`, `'bold-italic'`). |
| `canvas:drawRect` | `canvas:drawRect(mode, x, y, w, h)` | Dibuja un rectángulo en `(x, y)` de tamaño `(w, h)` usando `mode` `'fill'` (relleno) o `'frame'` (borde). |
| `canvas:drawText` | `canvas:drawText(x, y, text)` | Dibuja `text` a partir de `(x, y)` con el color y la fuente activos. |
| `canvas:compose` | `canvas:compose(x, y, src [, sx, sy, sw, sh])` | Compone otro lienzo `src` (o un subrectángulo recortado) sobre el lienzo destino en `(x, y)`. |
| `canvas:clear` | `canvas:clear([x, y, w, h])` | Limpia todo el lienzo o el rectángulo indicado con el color activo actual. |
| `canvas:flush` | `canvas:flush()` | Envía las operaciones de dibujo pendientes al plano gráfico del receptor. |

### Dibujando un Banner Interactivo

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

redraw('Presione ROJO para interactuar')

event.timer(5000, function()
  redraw('Tiempo activo: ' .. tostring(event.uptime()) .. ' ms')
end)
```

## La Tabla `settings`

La tabla global `settings` proporciona acceso directo desde Lua a las propiedades reservadas de entorno declaradas en nodos `application/x-ginga-settings` (véase [&lt;property&gt;](handbook/property.md)).

| Espacio de Nombres | Ejemplos de Propiedades | Descripción |
| :--- | :--- | :--- |
| `system.*` | `system.language`, `system.caption`, `system.subtitle`, `system.screenSize`, `system.returnBitRate`, `system.GingaNCL.version` | Capacidades de solo lectura del receptor, geometría de pantalla, accesibilidad y versión del entorno de ejecución. |
| `service.*` | `service.currentFocus`, `service.currentKeyMaster` | Índice de foco interactivo actual y nodo maestro de teclado (*key master*) que recibe los eventos del control remoto. |
| `user.*` | `user.age`, `user.location`, `user.genre` | Propiedades del perfil del espectador configuradas en el receptor (sujetas a permisos de privacidad). |
| `channel.*` | `channel.keyCapture`, `channel.virtualKeyboard` | Ajustes de interacción a nivel de canal que determinan qué grupos de teclas del control remoto captura la aplicación. |
| `default.*` | `default.focusBorderColor`, `default.focusBorderWidth`, `default.selBorderColor` | Estilos visuales predeterminados para nodos interactivos enfocados o seleccionados. |

```lua
local lang = settings.system.language or 'es'
local currentFocus = settings.service.currentFocus
```

## Lecturas Complementarias

- Código fuente completo de **[GingaHero](https://github.com/ginga-org-br/ginga-ncl-apps-community/tree/main/ginga-hero)** en NCL + Lua (`main.ncl`, `frame/hero.lua`, `frame/menu.lua`, `frame/engine.lua`, `frame/musica.lua`).
- [Descripción General de Ginga-NCL](index.md) e Informe Técnico PUC-Rio *Part 10: Imperative Objects in NCL (The NCLua Scripting Language)*.
- Referencias del Manual NCL: [&lt;media&gt;](handbook/media.md), [&lt;area&gt;](handbook/area.md) y [&lt;property&gt;](handbook/property.md).
- [Normas ABNT NBR 15606-2](../standards.md).
