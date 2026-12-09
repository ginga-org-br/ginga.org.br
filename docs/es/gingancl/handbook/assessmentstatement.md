---
title: "Elemento &lt;assessmentStatement&gt;"
---

# &lt;assessmentStatement&gt;

El elemento [&lt;assessmentStatement&gt;](assessmentstatement.md) se utiliza para comparar valores de variables
especificado en [&lt;attributeAssessment&gt;](attributeassessment.md) elementos, o para comparar los valores
de estas variables con valores absolutos especificados en [&lt;valueAssessment&gt;](valueassessment.md)
elementos.

El elemento [&lt;assessmentStatement&gt;](assessmentstatement.md) tiene un atributo *comparador*
que compara los valores inferidos de sus elementos secundarios
([&lt;attributeAssessment&gt;](attributeassessment.md) elementos y [&lt;valueAssessment&gt;](valueassessment.md) elementos).

### Ejemplos { data-search-exclude }

Este ejemplo usa `<assessmentStatement>` en un conector para evaluar una propiedad antes de activar una acción.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/assessmentStatement.ncl'}">assessmentStatement.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/assessmentStatement.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;assessmentStatement&gt;](assessmentstatement.md) | <u>*comparador*</u> | ([&lt;attributeAssessment&gt;](attributeassessment.md), ([&lt;attributeAssessment&gt;](attributeassessment.md) &#124; [&lt;valueAssessment&gt;](valueassessment.md))) | [&lt;compoundCondition&gt;](compoundcondition.md) o [&lt;compoundStatement&gt;](compoundstatement.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *comparador* | "eq", "ne", "gt", "lt", "gte" o "lte". | El atributo *comparador* compara los valores inferidos de los elementos secundarios del elemento [&lt;assessmentStatement&gt;](assessmentstatement.md). |
