---
title: Módulo canvas
description: Referência completa do módulo gráfico canvas de NCLua (ABNT NBR 15606-2), cobrindo atributos, primitivas 2D, texto, recorte, composição e flush.
---

# Módulo `canvas`

Um NCLua pode realizar operações gráficas 2D durante a apresentação de uma aplicação, como desenho de linhas, retângulos, texto e imagens.

Quando um NCLua é iniciado, o exibidor instancia automaticamente um objeto gráfico atribuído à variável global `canvas`, apontando para a [&lt;region&gt;](../handbook/region.md) associada ao nó de mídia NCLua no documento NCL. Caso o nó NCLua não esteja associado a nenhuma região, o valor de `canvas` será `nil`.

Por exemplo, para a região abaixo:

```xml
<region id="luaRegion" width="300" height="100" top="200" left="20"/>
```

a variável `canvas` corresponderá à região `luaRegion`, de dimensões `300x100`, posicionada em `(20, 200)`.

Além das primitivas gráficas, é possível instanciar novos canvas fora da tela (*layers*) por meio de [`canvas:new`](#canvasnew) e combiná-los com [`canvas:compose`](#canvascompose). Um objeto `canvas` mantém em seu estado atributos (cor, fonte, área de recorte etc.) acessados por métodos com prefixo `attr` que funcionam tanto para leitura (*getter*) quanto para escrita (*setter*).

Como o primeiro parâmetro de todos os métodos é `self`, utilize a notação de chamada de método de Lua com `:`:

```lua
myCanvas:drawRect('fill', 10, 10, 100, 100)
```

As coordenadas são sempre relativas ao canto superior esquerdo do canvas `(0, 0)`:

```lua
local width, height = canvas:attrSize()
canvas:drawLine(0, 0, width, height)
local img = canvas:new('image.png')
canvas:compose(100, 100, img)
canvas:flush()
```

## Métodos

| Método | Assinatura | Descrição |
| :--- | :--- | :--- |
| [`canvas:new`](#canvasnew) | `canvas:new(width, height)` ou `canvas:new(image_path)` | Cria um novo canvas vazio transparente ou carregado de uma imagem. |
| [`canvas:attrSize`](#canvasattrsize) | `width, height = canvas:attrSize()` | Retorna as dimensões do canvas em pixels. |
| [`canvas:attrColor`](#canvasattrcolor) | `canvas:attrColor([R, G, B [, A]] \| [color_name [, A]])` | Consulta ou define a cor ativa de desenho. |
| [`canvas:attrClip`](#canvasattrclip) | `canvas:attrClip([x, y, width, height])` | Consulta ou define a região limite para desenho no canvas. |
| [`canvas:attrCrop`](#canvasattrcrop) | `canvas:attrCrop([x, y, width, height])` | Consulta ou define a região de recorte usada quando este canvas é composto sobre outro. |
| [`canvas:attrFont`](#canvasattrfont) | `canvas:attrFont([face, size [, style]])` | Consulta ou define a família tipográfica, tamanho e estilo do texto. |
| [`canvas:drawLine`](#canvasdrawline) | `canvas:drawLine(x1, y1, x2, y2)` | Desenha uma linha entre `(x1, y1)` e `(x2, y2)`. |
| [`canvas:drawRect`](#canvasdrawrect) | `canvas:drawRect(mode, x, y, width, height)` | Desenha um retângulo (`'frame'` ou `'fill'`). |
| [`canvas:drawText`](#canvasdrawtext) | `canvas:drawText(x, y, text)` | Desenha `text` na posição `(x, y)`. |
| [`canvas:measureText`](#canvasmeasuretext) | `dx, dy = canvas:measureText(text)` | Retorna a largura e a altura do texto com a fonte ativa. |
| [`canvas:compose`](#canvascompose) | `canvas:compose(x, y, canvas_src [, sx, sy, sw, sh])` | Compõe pixel a pixel `canvas_src` sobre o canvas atual em `(x, y)`. |
| [`canvas:clear`](#canvasclear) | `canvas:clear([x, y, width, height])` | Limpa todo o canvas ou o retângulo especificado usando a cor ativa. |
| [`canvas:flush`](#canvasflush) | `canvas:flush()` | Atualiza o plano gráfico do receptor com as operações pendentes. |

### `canvas:new`

```lua
c = canvas:new(width, height)
img = canvas:new(image_path)
```

Instancia um novo objeto gráfico a partir de `canvas` para composição posterior.

- **Por dimensões (`width`, `height`)**: cria um canvas com largura `width` e altura `height` (`[number]`), inicializado com pixels totalmente transparentes.
- **Por imagem (`image_path`)**: cria um canvas cujo conteúdo é a imagem indicada pelo caminho `image_path` (`[string]`), preservando a transparência original.

### `canvas:attrSize`

```lua
width, height = canvas:attrSize()
```

Retorna as dimensões do canvas (somente leitura; não é possível redimensionar um canvas já instanciado).

- `width` (`[number]`): Largura em pixels.
- `height` (`[number]`): Altura em pixels.

### `canvas:attrColor`

```lua
R, G, B, A = canvas:attrColor()
canvas:attrColor(R, G, B [, A])
canvas:attrColor(color_name [, A])
```

Consulta ou define a cor ativa de desenho em `RGBA` (`0` a `255`, onde `A = 0` é totalmente transparente e `A = 255` é totalmente opaco). O valor inicial é `0, 0, 0, 255` (preto). Quando `A` é omitido, assume-se `255`.

As 16 cores NCL pré-definidas podem ser usadas por nome em `color_name`:

```lua
'white', 'aqua', 'lime', 'yellow', 'red',   'fuchsia', 'purple', 'maroon',
'blue',  'navy', 'teal', 'green',  'olive', 'silver',  'gray',   'black'
```

### `canvas:attrClip`

```lua
x, y, width, height = canvas:attrClip()
canvas:attrClip(x, y, width, height)
```

Consulta ou define o retângulo de recorte que limita onde as primitivas de desenho e [`canvas:compose`](#canvascompose) podem desenhar neste canvas. O valor inicial corresponde ao canvas inteiro.

### `canvas:attrCrop`

```lua
x, y, width, height = canvas:attrCrop()
canvas:attrCrop(x, y, width, height)
```

Consulta ou define a região de recorte deste canvas: quando ele for composto sobre outro canvas via [`canvas:compose`](#canvascompose), apenas essa sub-região será copiada (útil para folhas de sprites e animações quadro a quadro). O valor inicial é o canvas inteiro.

### `canvas:attrFont`

```lua
face, size, style = canvas:attrFont()
canvas:attrFont(face, size [, style])
```

Consulta ou define a fonte usada em [`canvas:drawText`](#canvasdrawtext) e [`canvas:measureText`](#canvasmeasuretext).

- `face` (`[string]`): Nome da família da fonte (por exemplo, `'Tiresias'`).
- `size` (`[number]`): Altura máxima da linha em pixels.
- `style` (`[string]`, opcional): `'bold'`, `'italic'`, `'bold-italic'` ou `nil` (estilo normal).

Qualquer valor não suportado gera erro; o valor inicial da fonte é indeterminado.

### `canvas:drawLine`

```lua
canvas:drawLine(x1, y1, x2, y2)
```

Desenha uma linha de `(x1, y1)` até `(x2, y2)` utilizando a cor ativa de [`canvas:attrColor`](#canvasattrcolor).

### `canvas:drawRect`

```lua
canvas:drawRect(mode, x, y, width, height)
```

Desenha um retângulo em `(x, y)` com dimensões `(width, height)` usando a cor ativa.

- `mode` (`[string]`): `'frame'` para desenhar apenas a moldura ou `'fill'` para preenchê-lo.

### `canvas:drawText`

```lua
canvas:drawText(x, y, text)
```

Desenha a string `text` na posição `(x, y)` utilizando a cor de [`canvas:attrColor`](#canvasattrcolor) e a fonte de [`canvas:attrFont`](#canvasattrfont).

### `canvas:measureText`

```lua
dx, dy = canvas:measureText(text)
```

Retorna a largura (`dx`) e a altura (`dy`) em pixels que `text` ocuparia ao ser desenhado com a fonte ativa de [`canvas:attrFont`](#canvasattrfont).

### `canvas:compose`

```lua
canvas:compose(x, y, canvas_src [, sx, sy, sw, sh])
```

Compõe pixel a pixel `canvas_src` (ou a sub-região definida por `sx, sy, sw, sh` ou por `canvas_src:attrCrop(...)`) sobre o canvas atual na posição `(x, y)`. O canvas de origem `canvas_src` não é modificado.

### `canvas:clear`

```lua
canvas:clear([x, y, width, height])
```

Limpa todo o canvas ou o retângulo especificado utilizando a cor ativa (incluindo o canal alpha, útil para apagar regiões transparentes com `canvas:attrColor(0, 0, 0, 0)`).

### `canvas:flush`

```lua
canvas:flush()
```

Envia para o plano gráfico do receptor o resultado das operações de desenho e composição acumuladas. Basta chamá-lo uma única vez ao final de uma sequência de operações gráficas.
