---
title: Módulo event
description: Referencia completa del módulo event de NCLua (ABNT NBR 15606-2), incluyendo las clases de eventos ncl, key, user, tcp, http y si y las funciones de registro, envío y temporizadores.
---

# Módulo `event`

El modelo de ejecución de un script NCLua está orientado a eventos: un *script* Lua para TV Digital funciona como un *manejador de eventos* que responde al control remoto, la sincronización del documento NCL, temporizadores y el canal de interactividad.

Durante la inicialización, antes de entrar en el bucle de eventos, el *script* debe registrar al menos una función manejadora mediante [`event.register`](#eventregister). A partir de entonces, toda acción de la aplicación ocurre en respuesta a los eventos recibidos.

```lua
-- código de inicialización
function handler(evt)
  -- código del manejador
end

event.register(handler)
```

Durante su ejecución, un NCLua también puede enviar eventos al entorno mediante [`event.post`](#eventpost) (por ejemplo, para señalar su finalización natural, modificar propiedades o enviar datos por red) o a sí mismo mediante la clase `user`.

## Clases de Eventos

Un evento se representa como una tabla Lua en la que el campo `class` es obligatorio e identifica la clase del evento:

```lua
{ class = 'key', type = 'press', key = '0' }
```

### Clase `'ncl'`

Un NCLua se comunica con el documento NCL contenedor exclusivamente mediante esta clase de eventos y los enlaces asociados a su nodo de medios (sin interferir directamente en otros medios del documento).

En los enlaces que accionan el NCLua, el formateador entrega al manejador registrado un evento describiendo la acción a ejecutar:

```xml
<link xconnector="onBeginStart">
  <bind role="onBegin" component="videoId"/>
  <bind role="start" component="luaId"/>
</link>
```

Cuando `videoId` comience, el NCLua recibirá:

```lua
{ class = 'ncl', type = 'presentation', action = 'start' }
```

De forma inversa, en enlaces cuya condición depende del NCLua:

```xml
<link xconnector="onEndStart">
  <bind role="onEnd" component="luaId"/>
  <bind role="start" component="imageId"/>
</link>
```

Cuando el NCLua publique el siguiente evento, el enlace iniciará `imageId`:

```lua
event.post { class = 'ncl', type = 'presentation', action = 'stop' }
```

Los dos tipos principales de la clase `ncl` son `'presentation'` y `'attribution'` (los eventos de selección de teclas se entregan mediante la clase [`'key'`](#clase-key)).

#### Tipo `'presentation'`

Controla la presentación del nodo NCLua o de un ancla ([&lt;area&gt;](../handbook/area.md)) específica. Cuando `area` (o `label`) se omite (`nil`), el evento corresponde al nodo completo.

- `class`: `'ncl'`
- `type`: `'presentation'`
- `area` / `label`: `[string]` Nombre del ancla asociada al evento (opcional).
- `action`: `[string]` `'start'`, `'stop'`, `'abort'`, `'pause'` o `'resume'`.

#### Tipo `'attribution'`

Controla propiedades ([&lt;property&gt;](../handbook/property.md)) del nodo NCLua bajo la misma máquina de estados que los eventos de presentación. La acción `start` corresponde a `role="set"` en un enlace NCL, y `value` es siempre una cadena (`string`, proveniente de un atributo XML).

Las propiedades del nodo NCL no tienen enlace automático con variables Lua: para modificar una propiedad, el script debe publicar un evento de atribución.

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
- `property` / `name`: `[string]` Nombre de la propiedad asociada al evento.
- `action`: `[string]` `'start'`, `'stop'`, `'abort'`, `'pause'` o `'resume'`.
- `value`: `[string]` Nuevo valor asignado a la propiedad.

### Clase `'key'`

Representa la entrada del control remoto cuando el objeto NCLua tiene el foco. Como el control remoto es únicamente un dispositivo de entrada, no tiene sentido publicar eventos `'key'` hacia `'out'`.

```lua
{ class = 'key', type = 'press', key = '0' }
```

- `class`: `'key'`
- `type`: `[string]` `'press'` o `'release'`.
- `key`: `[string]` Identificador de la tecla (por ejemplo, `'RED'`, `'GREEN'`, `'YELLOW'`, `'BLUE'`, `'CURSOR_UP'`, `'CURSOR_DOWN'`, `'CURSOR_LEFT'`, `'CURSOR_RIGHT'`, `'ENTER'`, `'BACK'`, `'0'`–`'9'`).

### Clase `'user'`

Permite a las aplicaciones definir eventos internos propios. No existen campos obligatorios además de `class`, y estos eventos se publican con destino `'in'`.

```lua
event.post('in', { class = 'user', data = 'mydata' })
```

### Clase `'tcp'`

Proporciona comunicación asíncrona mediante sockets TCP cliente sobre el canal de interactividad (canal de retorno).

#### Conexión (`connect`)

```lua
event.post {
  class = 'tcp',
  type = 'connect',
  host = '<addr>',
  port = 80,
  timeout = 5000,
}
```

El resultado se entrega al manejador de eventos registrado (`connection` y `error` son mutuamente excluyentes):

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

#### Envío y Recepción de Datos (`data`)

Envío de datos por el canal de retorno:

```lua
event.post {
  class = 'tcp',
  type = 'data',
  connection = '<identifier>',
  value = '<string>',
  timeout = 5000,
}
```

Recepción de datos (`connection` y `error` son nuevamente mutuamente excluyentes):

```lua
evt = {
  class = 'tcp',
  type = 'data',
  value = '<string>',
  connection = '<identifier>',
  error = '<err_msg>',
}
```

#### Desconexión (`disconnect`)

```lua
event.post {
  class = 'tcp',
  type = 'disconnect',
  connection = '<identifier>',
}
```

### Clases Adicionales (`'http'` y `'si'`)

En versiones más recientes de la norma (ABNT NBR 15606-2 / NCL 3.1+), el módulo `event` también define:

- **`'http'`**: Solicitudes y respuestas HTTP/HTTPS asíncronas (`type = 'response'`, `method`, `url`, `headers`, `body`, `code`, `error`).
- **`'si'`**: Notificaciones de Información de Servicio (SI/PSI) del flujo de radiodifusión (`type`, `section`, `pid`, `data`), cuando el receptor las soporta.

## Funciones

| Función | Firma | Descripción |
| :--- | :--- | :--- |
| [`event.register`](#eventregister) | `event.register([pos,] f [, class, ...])` | Registra la función `f` como manejadora de eventos, opcionalmente en la posición `pos` y filtrada por clase. |
| [`event.unregister`](#eventunregister) | `event.unregister(f)` | Elimina `f` de la lista de funciones manejadoras de eventos. |
| [`event.post`](#eventpost) | `event.post([dst,] evt)` | Publica la tabla de evento `evt` hacia `'out'` (formateador NCL, por defecto) o `'in'` (cola interna). |
| [`event.timer`](#eventtimer) | `event.timer(time, f)` | Programa la ejecución de `f` tras `time` milisegundos y devuelve una función para cancelarlo. |
| [`event.uptime`](#eventuptime) | `event.uptime()` | Devuelve el tiempo transcurrido en milisegundos desde el inicio de la aplicación. |

### `event.register`

```lua
event.register([pos,] f [, class, ...])
```

Registra `f` como manejadora de eventos.

- `pos` (`[number]`, opcional): Posición de inserción en la lista de manejadores. Si se omite, se añade al final.
- `f` (`[function]`): Función con firma `function f(evt)` que puede devolver `true` para indicar que el evento fue procesado y detener su envío a otros manejadores.
- `class, ...` (opcional): Filtros de clase y campos específicos (por ejemplo, `event.register(onKey, 'key')`).

El formateador garantiza que los manejadores reciben los eventos en el orden de registro mientras ninguno devuelva `true`. Cada manejador debe retornar rápidamente, ya que ningún otro evento se procesa mientras está ejecutándose.

### `event.unregister`

```lua
event.unregister(f)
```

Elimina la función `f` de la lista de manejadores; los eventos futuros dejarán de enviársele.

- `f` (`[function]`): Función manejadora registrada previamente.

### `event.post`

```lua
sent, err_msg = event.post([dst,] evt)
```

Publica la tabla de evento `evt`.

- `dst` (`[string]`, opcional): Destinatario del evento: `'in'` (cola interna de la propia aplicación) o `'out'` (formateador NCL, valor por defecto).
- `evt` (`[table]`): Tabla que describe el evento.

Devuelve:

- `sent` (`[boolean]`): Indica si el evento se envió con éxito.
- `err_msg` (`[string]`): Mensaje de error en caso de fallo.

### `event.timer`

```lua
unreg = event.timer(time, f)
```

Crea un temporizador que expira tras `time` milisegundos e invoca `f()`.

- `time` (`[number]`): Retardo en milisegundos. El valor `0` es válido y programa `f` para ejecutarse cuanto antes (nunca de forma síncrona dentro de un manejador activo).
- `f` (`[function]`): Función de retorno sin parámetros (`function() end`), que también debe retornar rápidamente.

Devuelve:

- `unreg` (`[function]`): Función que cancela el temporizador al ser invocada.

### `event.uptime`

```lua
ms = event.uptime()
```

Devuelve el número de milisegundos transcurridos desde el inicio de la ejecución del script NCLua.
