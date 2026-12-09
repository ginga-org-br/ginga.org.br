---
title: "Elemento &lt;bindParam&gt;"
---

# &lt;bindParam&gt;

El elemento [&lt;bindParam&gt;](bindparam.md) se utiliza para atribuir un valor a un parámetro
definido por el elemento [&lt;connectorParam&gt;](connectorparam.md) de [&lt;causalConnector&gt;](causalconnector.md)
elemento referido por el elemento padre [&lt;link&gt;](link.md).  El alcance de la
El valor atribuido se limita al elemento principal [&lt;bind&gt;](bind.md).

En un elemento [&lt;bindParam&gt;](bindparam.md) el atributo *name* hace referencia al nombre
de un parámetro de conector, mientras que el atributo *valor* define un valor
que se asignará al parámetro respectivo.

### Ejemplos { data-search-exclude }

Este ejemplo pasa un parámetro de retardo a un `<bind>` específico mediante `<bindParam>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindParam.ncl'}">bindParam.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindParam.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;bindParam&gt;](bindparam.md) | <u>*nombre*</u>, <u>*valor*</u> | -- | [&lt;bind&gt;](bind.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *nombre* | Puede recibir cualquier valor de cadena que comience con una letra o un guión bajo y que solo contenga letras, dígitos, `"."` y `"_"`. | El atributo *name* identifica de forma única el parámetro dentro del elemento [&lt;causalConnector&gt;](causalconnector.md) al que se hace referencia. |
| *valor* | Depende del parámetro definido por el elemento [&lt;connectorParam&gt;](connectorparam.md). | El atributo *valor* identifica de forma única el parámetro dentro del elemento [&lt;causalConnector&gt;](causalconnector.md) referido. |