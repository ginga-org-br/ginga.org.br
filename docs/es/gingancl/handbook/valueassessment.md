---
title: "Elemento &lt;valueAssessment&gt;"
---

# &lt;valueAssessment&gt;

El elemento [&lt;valueAssessment&gt;](valueassessment.md) se utiliza para definir un valor a comparar
contra otros valores de variables especificados por [&lt;attributeAssessment&gt;](attributeassessment.md)
elementos.

El elemento [&lt;valueAssessment&gt;](valueassessment.md) tiene un atributo de valor que puede asumir un
valor del estado del evento ("ocurriendo", "pausado" o "inactivo"), o cualquier valor que se deba
comparado con una propiedad de nodo o atributo de evento ("ocurrencias" o
"repetición").

### Ejemplos { data-search-exclude }

Este ejemplo compara una propiedad con un valor literal mediante `<valueAssessment>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/valueAssessment.ncl'}">valueAssessment.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/valueAssessment.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;valueAssessment&gt;](valueassessment.md) | <u>*valor*</u> | -- | [&lt;assessmentStatement&gt;](assessmentstatement.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *valor* | <p>String.</p><p>Puede ser un valor de estado de evento ("ocurriendo", "en pausa" o "inactivo"), o cualquier valor que se compare con una propiedad de nodo o atributo de evento ("ocurrencias" o "repeticiones").</p> | El atributo *valor* define un valor que se comparará en [&lt;assessmentStatement&gt;](assessmentstatement.md) elementos. |