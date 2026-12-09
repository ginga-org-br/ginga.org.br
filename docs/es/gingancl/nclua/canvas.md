---
title: Módulo canvas
description: Referencia completa del módulo gráfico canvas de NCLua (ABNT NBR 15606-2), cubriendo atributos, primitivas 2D, medición de texto, recorte, composición y flush.
---

# Módulo `canvas`

Un script NCLua puede realizar operaciones gráficas 2D durante la presentación de una aplicación, como dibujar líneas, rectángulos, texto e imágenes.

Cuando se inicia un NCLua, el entorno crea automáticamente un objeto gráfico asignado a la variable global `canvas`, vinculado a la [&lt;region&gt;](../handbook/region.md) asociada al nodo de medios NCLua en el documento NCL. Si el nodo NCLua no está asociado a ninguna región, el valor de `canvas` será `nil`.

Por ejemplo, dada la región siguiente:

```xml
<region id="luaRegion" width="300" height="100" top="200" left="20"/>
```

la variable `canvas` corresponderá a `luaRegion`, de dimensiones `300x100`, ubicada en `(20, 200)`.

Además de las primitivas gráficas, es posible instanciar nuevos lienzos fuera de pantalla (*layers*) mediante [`canvas:new`](#canvasnew) y combinarlos con [`canvas:compose`](#canvascompose). Un objeto `canvas` mantiene atributos de estado (color, fuente, recorte) accesibles mediante métodos con prefijo `attr` que funcionan tanto para lectura (*getter*) como para escritura (*setter*).

Como el primer parámetro de todos los métodos es `self`, utilice el operador `:` de llamada a método de Lua:

```lua
myCanvas:drawRect('fill', 10, 10, 100, 100)
```

Las coordenadas son siempre relativas a la esquina superior izquierda `(0, 0)` del lienzo:

```lua
local width, height = canvas:attrSize()
canvas:drawLine(0, 0, width, height)
local img = canvas:new('image.png')
canvas:compose(100, 100, img)
canvas:flush()
```

## Métodos

| Método | Firma | Descripción |
| :--- | :--- | :--- |
| [`canvas:new`](#canvasnew) | `canvas:new(width, height)` o `canvas:new(image_path)` | Crea un nuevo lienzo transparente o cargado desde una imagen. |
| [`canvas:attrSize`](#canvasattrsize) | `width, height = canvas:attrSize()` | Devuelve las dimensiones del lienzo en píxeles. |
| [`canvas:attrColor`](#canvasattrcolor) | `canvas:attrColor([R, G, B [, A]] \| [color_name [, A]])` | Consulta o establece el color activo de dibujo. |
| [`canvas:attrClip`](#canvasattrclip) | `canvas:attrClip([x, y, width, height])` | Consulta o establece la región límite de dibujo en el lienzo. |
| [`canvas:attrCrop`](#canvasattrcrop) | `canvas:attrCrop([x, y, width, height])` | Consulta o establece la región de recorte al componer este lienzo sobre otro. |
| [`canvas:attrFont`](#canvasattrfont) | `canvas:attrFont([face, size [, style]])` | Consulta o establece la familia tipográfica, tamaño y estilo del texto. |
| [`canvas:drawLine`](#canvasdrawline) | `canvas:drawLine(x1, y1, x2, y2)` | Dibuja una línea entre `(x1, y1)` y `(x2, y2)`. |
| [`canvas:drawRect`](#canvasdrawrect) | `canvas:drawRect(mode, x, y, width, height)` | Dibuja un rectángulo (`'frame'` o `'fill'`). |
| [`canvas:drawText`](#canvasdrawtext) | `canvas:drawText(x, y, text)` | Dibuja `text` en la posición `(x, y)`. |
| [`canvas:measureText`](#canvasmeasuretext) | `dx, dy = canvas:measureText(text)` | Devuelve el ancho y alto en píxeles del texto con la fuente activa. |
| [`canvas:compose`](#canvascompose) | `canvas:compose(x, y, canvas_src [, sx, sy, sw, sh])` | Compone píxel a píxel `canvas_src` sobre el lienzo actual en `(x, y)`. |
| [`canvas:clear`](#canvasclear) | `canvas:clear([x, y, width, height])` | Limpia todo el lienzo o el rectángulo indicado con el color activo. |
| [`canvas:flush`](#canvasflush) | `canvas:flush()` | Actualiza el plano gráfico del receptor con las operaciones pendientes. |

### `canvas:new`

```lua
c = canvas:new(width, height)
img = canvas:new(image_path)
```

Instancia un nuevo objeto gráfico a partir de `canvas` para composición posterior.

- **Por dimensiones (`width`, `height`)**: crea un lienzo de ancho `width` y alto `height` (`[number]`), inicializado con píxeles totalmente transparentes.
- **Por imagen (`image_path`)**: crea un lienzo cargado desde la imagen en `image_path` (`[string]`), conservando la transparencia original.

### `canvas:attrSize`

```lua
width, height = canvas:attrSize()
```

Devuelve las dimensiones del lienzo (solo lectura; no es posible redimensionar un lienzo ya instanciado).

- `width` (`[number]`): Ancho en píxeles.
- `height` (`[number]`): Alto en píxeles.

### `canvas:attrColor`

```lua
R, G, B, A = canvas:attrColor()
canvas:attrColor(R, G, B [, A])
canvas:attrColor(color_name [, A])
```

Consulta o establece el color activo de dibujo en `RGBA` (`0` a `255`, donde `A = 0` es totalmente transparente y `A = 255` es totalmente opaco). El valor inicial es `0, 0, 0, 255` (negro). Si se omite `A`, se asume `255`.

Se puede indicar cualquiera de los 16 colores NCL predefinidos en `color_name`:

```lua
'white', 'aqua', 'lime', 'yellow', 'red',   'fuchsia', 'purple', 'maroon',
'blue',  'navy', 'teal', 'green',  'olive', 'silver',  'gray',   'black'
```

### `canvas:attrClip`

```lua
x, y, width, height = canvas:attrClip()
canvas:attrClip(x, y, width, height)
```

Consulta o establece el rectángulo de recorte que limita dónde pueden operar las primitivas de dibujo y [`canvas:compose`](#canvascompose) sobre este lienzo. Por defecto abarca todo el lienzo.

### `canvas:attrCrop`

```lua
x, y, width, height = canvas:attrCrop()
canvas:attrCrop(x, y, width, height)
```

Consulta o establece la región de recorte de este lienzo: cuando se componga sobre otro con [`canvas:compose`](#canvascompose), solo se copiará esa subregión (útil para hojas de sprites y animaciones cuadro a cuadro). Por defecto abarca todo el lienzo.

### `canvas:attrFont`

```lua
face, size, style = canvas:attrFont()
canvas:attrFont(face, size [, style])
```

Consulta o establece la fuente utilizada por [`canvas:drawText`](#canvasdrawtext) y [`canvas:measureText`](#canvasmeasuretext).

- `face` (`[string]`): Nombre de la familia tipográfica (por ejemplo, `'Tiresias'`).
- `size` (`[number]`): Altura máxima de línea en píxeles.
- `style` (`[string]`, opcional): `'bold'`, `'italic'`, `'bold-italic'` o `nil` (normal).

Los valores no soportados generan un error; el valor inicial de la fuente es indeterminado.

### `canvas:drawLine`

```lua
canvas:drawLine(x1, y1, x2, y2)
```

Dibuja una línea de `(x1, y1)` a `(x2, y2)` con el color activo de [`canvas:attrColor`](#canvasattrcolor).

### `canvas:drawRect`

```lua
canvas:drawRect(mode, x, y, width, height)
```

Dibuja un rectángulo en `(x, y)` de tamaño `(width, height)` con el color activo.

- `mode` (`[string]`): `'frame'` para dibujar solo el borde o `'fill'` para rellenarlo.

### `canvas:drawText`

```lua
canvas:drawText(x, y, text)
```

Dibuja `text` en la posición `(x, y)` utilizando el color de [`canvas:attrColor`](#canvasattrcolor) y la fuente de [`canvas:attrFont`](#canvasattrfont).

### `canvas:measureText`

```lua
dx, dy = canvas:measureText(text)
```

Devuelve el ancho (`dx`) y el alto (`dy`) en píxeles que ocuparía `text` al dibujarse con la fuente activa de [`canvas:attrFont`](#canvasattrfont).

### `canvas:compose`

```lua
canvas:compose(x, y, canvas_src [, sx, sy, sw, sh])
```

Compone píxel a píxel `canvas_src` (o la subregión definida por `sx, sy, sw, sh` o por `canvas_src:attrCrop(...)`) sobre el lienzo destino en `(x, y)`. El lienzo de origen `canvas_src` no se modifica.

### `canvas:clear`

```lua
canvas:clear([x, y, width, height])
```

Limpia todo el lienzo o el rectángulo especificado utilizando el color activo (incluido el canal alfa, útil para limpiar de forma transparente con `canvas:attrColor(0, 0, 0, 0)`).

### `canvas:flush`

```lua
canvas:flush()
```

Envía al plano gráfico del receptor el resultado de las operaciones de dibujo y composición pendientes. Basta invocarlo una sola vez tras una secuencia de operaciones gráficas.
