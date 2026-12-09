---
title: "Elemento &lt;metadata&gt;"
---

# &lt;metadata&gt;

El elemento [&lt;metadata&gt;](metadata.md) contiene metainformación sobre una NCL
documento. El reproductor NCL no lo utiliza para la presentación de la aplicación,
pero se puede utilizar para otros agentes de usuario de NCL.

El elemento [&lt;metadata&gt;](metadata.md) actúa como elemento raíz de un árbol RDF.

### Ejemplos { data-search-exclude }

Este ejemplo incrusta metadatos estructurados en RDF/Dublin Core dentro de `<metadata>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/metadata.ncl'}">metadata.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/metadata.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;metadata&gt;](metadata.md) | -- | -- | [&lt;body&gt;](body.md) o [&lt;context&gt;](context.md) |