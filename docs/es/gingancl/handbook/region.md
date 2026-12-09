---
title: "Elemento &lt;region&gt;"
---

# &lt;region&gt;

El elemento [&lt;region&gt;](region.md) define los valores iniciales de las propiedades *left*, *right*, *top*, *bottom*, *height*, *width* y *zIndex* de un elemento [&lt;media&gt;](media.md) que hace referencia a él indirectamente mediante un elemento [&lt;descriptor&gt;](descriptor.md).

La posición de una región, especificada por sus atributos *top*, *bottom*, *left* y *right*, es siempre relativa a la geometría padre, definida por el elemento [&lt;region&gt;](region.md) padre o por el área total del dispositivo en el caso de las regiones del primer nivel de anidamiento.

Los atributos *top* y *left* son los atributos principales de posicionamiento de región. Sitúan la esquina superior izquierda de la región a la distancia especificada desde el borde superior izquierdo de la región padre (o del borde superior izquierdo del dispositivo en el caso de la región más externa). En ocasiones resulta útil especificar explícitamente *bottom* y *right*: sus valores indican la distancia entre la esquina inferior derecha de la región y la esquina inferior derecha de la región padre (o el borde inferior derecho del dispositivo en el caso de la región más externa).

<figure class="ginga-diagram-figure">
<svg class="ginga-diagram ginga-diagram--region" viewBox="0 0 460 310" role="img" aria-label="Geometría de posicionamiento de región NCL">
  <defs>
    <marker id="reg-arrow-es" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor"></path>
    </marker>
  </defs>
  <rect class="ginga-diagram__parent-box" x="96" y="48" width="344" height="246"></rect>
  <rect class="ginga-diagram__child-box" x="212" y="132" width="114" height="82"></rect>
  <line class="ginga-diagram__guide" x1="212" y1="48" x2="212" y2="132"></line>
  <line class="ginga-diagram__guide" x1="326" y1="48" x2="326" y2="132"></line>
  <line class="ginga-diagram__guide" x1="96" y1="132" x2="212" y2="132"></line>
  <line class="ginga-diagram__guide" x1="96" y1="214" x2="212" y2="214"></line>
  <line class="ginga-diagram__dim" x1="96" y1="16" x2="96" y2="38"></line>
  <line class="ginga-diagram__dim" x1="212" y1="16" x2="212" y2="38"></line>
  <line class="ginga-diagram__dim" x1="326" y1="16" x2="326" y2="38"></line>
  <line class="ginga-diagram__dim" x1="440" y1="16" x2="440" y2="38"></line>
  <line class="ginga-diagram__dim" x1="96" y1="27" x2="132" y2="27"></line>
  <line class="ginga-diagram__dim" x1="176" y1="27" x2="210" y2="27" marker-end="url(#reg-arrow-es)"></line>
  <text class="ginga-diagram__edge-label" x="154" y="32" text-anchor="middle">left</text>
  <line class="ginga-diagram__dim" x1="214" y1="27" x2="238" y2="27" marker-start="url(#reg-arrow-es)"></line>
  <line class="ginga-diagram__dim" x1="300" y1="27" x2="324" y2="27" marker-end="url(#reg-arrow-es)"></line>
  <text class="ginga-diagram__edge-label" x="269" y="32" text-anchor="middle">width</text>
  <line class="ginga-diagram__dim" x1="328" y1="27" x2="356" y2="27" marker-start="url(#reg-arrow-es)"></line>
  <line class="ginga-diagram__dim" x1="406" y1="27" x2="440" y2="27"></line>
  <text class="ginga-diagram__edge-label" x="381" y="32" text-anchor="middle">right</text>
  <line class="ginga-diagram__dim" x1="38" y1="48" x2="62" y2="48"></line>
  <line class="ginga-diagram__dim" x1="38" y1="132" x2="62" y2="132"></line>
  <line class="ginga-diagram__dim" x1="38" y1="214" x2="62" y2="214"></line>
  <line class="ginga-diagram__dim" x1="38" y1="294" x2="62" y2="294"></line>
  <line class="ginga-diagram__dim" x1="50" y1="48" x2="50" y2="74"></line>
  <line class="ginga-diagram__dim" x1="50" y1="104" x2="50" y2="130" marker-end="url(#reg-arrow-es)"></line>
  <text class="ginga-diagram__edge-label" x="50" y="95" text-anchor="middle">top</text>
  <line class="ginga-diagram__dim" x1="50" y1="134" x2="50" y2="156" marker-start="url(#reg-arrow-es)"></line>
  <line class="ginga-diagram__dim" x1="50" y1="188" x2="50" y2="212" marker-end="url(#reg-arrow-es)"></line>
  <text class="ginga-diagram__edge-label" x="50" y="177" text-anchor="middle">height</text>
  <line class="ginga-diagram__dim" x1="50" y1="216" x2="50" y2="238" marker-start="url(#reg-arrow-es)"></line>
  <line class="ginga-diagram__dim" x1="50" y1="268" x2="50" y2="294"></line>
  <text class="ginga-diagram__edge-label" x="50" y="258" text-anchor="middle">bottom</text>
  <text class="ginga-diagram__node-label" x="269" y="178" text-anchor="middle">region</text>
  <text class="ginga-diagram__parent-label" x="269" y="266" text-anchor="middle">región padre</text>
</svg>
</figure>

Las regiones hijas no pueden ubicarse fuera del área establecida por sus regiones padre.

El atributo *zIndex* especifica la precedencia de superposición de la región, donde las regiones con valores mayores de *zIndex* se apilan sobre las regiones con valores menores de *zIndex*.

### Ejemplos { data-search-exclude }

Este ejemplo anida una `<region>` hija dentro de una `<region>` padre usando coordenadas porcentuales relativas.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/region.ncl'}">region.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/region.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;region&gt;](region.md) | <u>*id*</u>, *title*, *left*, *right*, *top*, *bottom*, *height*, *width*, *zIndex* | ([&lt;region&gt;](region.md))* | [&lt;regionBase&gt;](regionbase.md) o [&lt;region&gt;](region.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *id* | Puede recibir cualquier valor de cadena que comience con una letra o un guión bajo y que solo contenga letras, dígitos, `"."` y `"_"`. | El atributo *id* identifica de forma única al elemento dentro de un documento. |
| *title* | Cadena. | El atributo *title* contiene información consultiva. Los valores del atributo *title* pueden ser representados por los agentes de usuario de diversas maneras. |
| *left* | <p>Un número real en el rango \[0,100\] que termina con el carácter `"%"` (por ejemplo, "30%"), o un entero positivo que especifica el valor del atributo en píxeles. Para valores en píxeles, el calificador de unidad "px" puede omitirse.</p><p>El valor predeterminado es "0%", si el valor del atributo no puede calcularse a partir de los atributos *width* y *right*.</p> | Posición izquierda del contenido en relación con su región padre (o el dispositivo en el caso de la región más externa), expresada como un porcentaje de la dimensión *width* de la región padre (o el ancho del dispositivo en el caso de la región más externa), o como un valor absoluto. Coloca la posición izquierda de la región a la distancia especificada desde el borde izquierdo de la región padre (o el borde izquierdo del dispositivo en el caso de la región más externa). |
| *right* | <p>Un número real en el rango \[0,100\] que termina con el carácter `"%"` (por ejemplo, "30%"), o un entero positivo que especifica el valor del atributo en píxeles. Para valores en píxeles, el calificador de unidad "px" puede omitirse.</p><p>El valor predeterminado es "0%", si el valor del atributo no puede calcularse a partir de los atributos *width* y *left*.</p> | Posición derecha del contenido en relación con su región padre (o el dispositivo en el caso de la región más externa), expresada como un porcentaje de la dimensión *width* de la región padre (o el ancho del dispositivo en el caso de la región más externa), o como un valor absoluto. Coloca la posición derecha de la región a la distancia especificada desde el borde derecho de la región padre (o el borde derecho del dispositivo en el caso de la región más externa). |
| *top* | <p>Un número real en el rango \[0,100\] que termina con el carácter `"%"` (por ejemplo, "30%"), o un entero positivo que especifica el valor del atributo en píxeles. Para valores en píxeles, el calificador de unidad "px" puede omitirse.</p><p>El valor predeterminado es "0%", si el valor del atributo no puede calcularse a partir de los atributos *height* y *bottom*.</p> | Posición superior del contenido en relación con su región padre (o el dispositivo en el caso de la región más externa), expresada como un porcentaje de la dimensión *height* de la región padre (o la altura del dispositivo en el caso de la región más externa), o como un valor absoluto. Coloca la posición superior de la región a la distancia especificada desde el borde superior de la región padre (o el borde superior del dispositivo en el caso de la región más externa). |
| *bottom* | <p>Un número real en el rango \[0,100\] que termina con el carácter `"%"` (por ejemplo, "30%"), o un entero positivo que especifica el valor del atributo en píxeles. Para valores en píxeles, el calificador de unidad "px" puede omitirse.</p><p>El valor predeterminado es "0%", si el valor del atributo no puede calcularse a partir de los atributos *height* y *top*.</p> | Posición inferior del contenido en relación con su región padre (o el dispositivo en el caso de la región más externa), expresada como un porcentaje de la dimensión *height* de la región padre (o la altura del dispositivo en el caso de la región más externa), o como un valor absoluto. Coloca la posición inferior de la región a la distancia especificada desde el borde inferior de la región padre (o el borde inferior del dispositivo en el caso de la región más externa). |
| *height* | <p>Un número real en el rango \[0,100\] que termina con el carácter `"%"` (por ejemplo, "30%"), o un entero positivo que especifica el valor del atributo en píxeles. Para valores en píxeles, el calificador de unidad "px" puede omitirse.</p><p>El valor predeterminado es "100%" de la dimensión *height* de la región padre (o la altura del dispositivo en el caso de la región más externa).</p> | Altura del contenido a exhibir, expresada como un porcentaje de la dimensión *height* de la región padre (o la altura del dispositivo en el caso de la región más externa), o como un valor absoluto. |
| *width* | <p>Un número real en el rango \[0,100\] que termina con el carácter `"%"` (por ejemplo, "30%"), o un entero positivo que especifica el valor del atributo en píxeles. Para valores en píxeles, el calificador de unidad "px" puede omitirse.</p><p>El valor predeterminado es "100%" de la dimensión *width* de la región padre (o el ancho del dispositivo en el caso de la región más externa).</p> | Ancho del contenido a exhibir, expresado como un porcentaje de la dimensión *width* de la región padre (o el ancho del dispositivo en el caso de la región más externa), o como un valor absoluto. |
| *zIndex* | <p>Un número entero en el rango \[0,255\].</p><p>El valor predeterminado es 0.</p> | El atributo *zIndex* especifica la precedencia de superposición, donde los objetos con mayores valores de *zIndex* se apilan encima de los objetos con menores valores de *zIndex*. |
