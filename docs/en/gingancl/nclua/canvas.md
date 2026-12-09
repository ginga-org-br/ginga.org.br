---
title: canvas Module
description: Complete reference for the NCLua canvas graphics module (ABNT NBR 15606-2), covering attributes, 2D primitives, text measurement, clipping, cropping, compositing, and flush.
---

# `canvas` Module

An NCLua script can perform 2D graphics operations during an application's presentation, including drawing lines, rectangles, text, and images.

When an NCLua script starts, the runtime automatically creates a graphics object assigned to the global variable `canvas`, bound to the [&lt;region&gt;](../handbook/region.md) associated with the NCLua media node in the NCL document. If the NCLua media node is not bound to any region, `canvas` is `nil`.

For example, given the region below:

```xml
<region id="luaRegion" width="300" height="100" top="200" left="20"/>
```

the `canvas` variable corresponds to `luaRegion`, sized `300x100` at position `(20, 200)`.

In addition to drawing primitives, scripts can instantiate off-screen canvas layers using [`canvas:new`](#canvasnew) and combine them with [`canvas:compose`](#canvascompose). A `canvas` object holds state attributes (color, font, clip/crop bounds) accessed through `attr*` methods that act as both getters and setters.

Because the first parameter of every method is `self`, call methods with Lua's `:` colon operator:

```lua
myCanvas:drawRect('fill', 10, 10, 100, 100)
```

Coordinates are always relative to the top-left corner `(0, 0)` of the canvas:

```lua
local width, height = canvas:attrSize()
canvas:drawLine(0, 0, width, height)
local img = canvas:new('image.png')
canvas:compose(100, 100, img)
canvas:flush()
```

## Methods

| Method | Signature | Description |
| :--- | :--- | :--- |
| [`canvas:new`](#canvasnew) | `canvas:new(width, height)` or `canvas:new(image_path)` | Creates a new transparent off-screen canvas or loads one from an image file. |
| [`canvas:attrSize`](#canvasattrsize) | `width, height = canvas:attrSize()` | Returns the canvas dimensions in pixels. |
| [`canvas:attrColor`](#canvasattrcolor) | `canvas:attrColor([R, G, B [, A]] \| [color_name [, A]])` | Gets or sets the active drawing color. |
| [`canvas:attrClip`](#canvasattrclip) | `canvas:attrClip([x, y, width, height])` | Gets or sets the clipping rectangle limiting where drawing occurs. |
| [`canvas:attrCrop`](#canvasattrcrop) | `canvas:attrCrop([x, y, width, height])` | Gets or sets the source crop region used when this canvas is composed onto another. |
| [`canvas:attrFont`](#canvasattrfont) | `canvas:attrFont([face, size [, style]])` | Gets or sets the font family, pixel size, and style. |
| [`canvas:drawLine`](#canvasdrawline) | `canvas:drawLine(x1, y1, x2, y2)` | Draws a line between `(x1, y1)` and `(x2, y2)`. |
| [`canvas:drawRect`](#canvasdrawrect) | `canvas:drawRect(mode, x, y, width, height)` | Draws a rectangle (`'frame'` or `'fill'`). |
| [`canvas:drawText`](#canvasdrawtext) | `canvas:drawText(x, y, text)` | Renders `text` at position `(x, y)`. |
| [`canvas:measureText`](#canvasmeasuretext) | `dx, dy = canvas:measureText(text)` | Returns the pixel width and height of `text` using the active font. |
| [`canvas:compose`](#canvascompose) | `canvas:compose(x, y, canvas_src [, sx, sy, sw, sh])` | Pixel-composes `canvas_src` onto the target canvas at `(x, y)`. |
| [`canvas:clear`](#canvasclear) | `canvas:clear([x, y, width, height])` | Clears the full canvas or specified rectangle with the active color. |
| [`canvas:flush`](#canvasflush) | `canvas:flush()` | Commits pending drawing and compositing operations to the display plane. |

### `canvas:new`

```lua
c = canvas:new(width, height)
img = canvas:new(image_path)
```

Instantiates a new graphics object from `canvas` for subsequent compositing.

- **By dimensions (`width`, `height`)**: creates a canvas of size `width` by `height` (`[number]`), initialized with fully transparent pixels.
- **By image (`image_path`)**: creates a canvas loaded from the image at `image_path` (`[string]`), preserving the original image transparency.

### `canvas:attrSize`

```lua
width, height = canvas:attrSize()
```

Returns the canvas dimensions (read-only; an instantiated canvas cannot be resized).

- `width` (`[number]`): Width in pixels.
- `height` (`[number]`): Height in pixels.

### `canvas:attrColor`

```lua
R, G, B, A = canvas:attrColor()
canvas:attrColor(R, G, B [, A])
canvas:attrColor(color_name [, A])
```

Gets or sets the active drawing color in `RGBA` (`0`–`255`, where `A = 0` is fully transparent and `A = 255` is fully opaque). The default value is `0, 0, 0, 255` (black). When `A` is omitted, `255` is assumed.

Any of the 16 predefined NCL color names may be passed as `color_name`:

```lua
'white', 'aqua', 'lime', 'yellow', 'red',   'fuchsia', 'purple', 'maroon',
'blue',  'navy', 'teal', 'green',  'olive', 'silver',  'gray',   'black'
```

### `canvas:attrClip`

```lua
x, y, width, height = canvas:attrClip()
canvas:attrClip(x, y, width, height)
```

Gets or sets the clipping rectangle that restricts where drawing primitives and [`canvas:compose`](#canvascompose) operate on this canvas. Defaults to the entire canvas.

### `canvas:attrCrop`

```lua
x, y, width, height = canvas:attrCrop()
canvas:attrCrop(x, y, width, height)
```

Gets or sets the crop region of this canvas: when composed onto another canvas with [`canvas:compose`](#canvascompose), only this sub-rectangle is copied (useful for sprite sheets and frame-by-frame animations). Defaults to the entire canvas.

### `canvas:attrFont`

```lua
face, size, style = canvas:attrFont()
canvas:attrFont(face, size [, style])
```

Gets or sets the font used by [`canvas:drawText`](#canvasdrawtext) and [`canvas:measureText`](#canvasmeasuretext).

- `face` (`[string]`): Font family name (for example, `'Tiresias'`).
- `size` (`[number]`): Maximum line height in pixels.
- `style` (`[string]`, optional): `'bold'`, `'italic'`, `'bold-italic'`, or `nil` (regular).

Unsupported values raise an error; the initial font value is implementation-defined.

### `canvas:drawLine`

```lua
canvas:drawLine(x1, y1, x2, y2)
```

Draws a line from `(x1, y1)` to `(x2, y2)` using the active color from [`canvas:attrColor`](#canvasattrcolor).

### `canvas:drawRect`

```lua
canvas:drawRect(mode, x, y, width, height)
```

Draws a rectangle at `(x, y)` with size `(width, height)` using the active color.

- `mode` (`[string]`): `'frame'` for an outline only or `'fill'` for a filled rectangle.

### `canvas:drawText`

```lua
canvas:drawText(x, y, text)
```

Renders `text` at `(x, y)` using the active color from [`canvas:attrColor`](#canvasattrcolor) and font from [`canvas:attrFont`](#canvasattrfont).

### `canvas:measureText`

```lua
dx, dy = canvas:measureText(text)
```

Returns the width (`dx`) and height (`dy`) in pixels that `text` occupies when rendered with the active font from [`canvas:attrFont`](#canvasattrfont).

### `canvas:compose`

```lua
canvas:compose(x, y, canvas_src [, sx, sy, sw, sh])
```

Composes `canvas_src` pixel by pixel (or the sub-rectangle defined by `sx, sy, sw, sh` or `canvas_src:attrCrop(...)`) onto the target canvas at `(x, y)`. The source `canvas_src` is not modified.

### `canvas:clear`

```lua
canvas:clear([x, y, width, height])
```

Clears the entire canvas or specified rectangle using the active color (including alpha, allowing transparent clears with `canvas:attrColor(0, 0, 0, 0)`).

### `canvas:flush`

```lua
canvas:flush()
```

Flushes accumulated drawing and compositing operations to the receiver graphics plane. Calling it once after a batch of drawing operations is sufficient.
