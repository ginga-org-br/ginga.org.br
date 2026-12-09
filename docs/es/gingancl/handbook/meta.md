---
title: "Elemento &lt;meta&gt;"
---

# &lt;meta&gt;

El elemento [&lt;meta&gt;](meta.md) contiene metainformación sobre un documento NCL. eso
El reproductor NCL no lo utiliza para la presentación de la aplicación, pero puede
utilizado para otros agentes de usuario de NCL.

El elemento [&lt;meta&gt;](meta.md) especifica un único par propiedad-valor.

### Ejemplos { data-search-exclude }

Este ejemplo adjunta pares clave-valor de metadatos al documento mediante `<meta>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/meta.ncl'}">meta.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/meta.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;meta&gt;](meta.md) | <u>*nombre*</u>, <u>*contenido*</u> | -- | [&lt;body&gt;](body.md) o [&lt;context&gt;](context.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *nombre* | Cadena. | Nombre de metadatos. |
| *contenido* | Cadena. | Valor de los metadatos. |