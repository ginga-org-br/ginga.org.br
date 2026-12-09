---
title: "Elemento &lt;metadata&gt;"
---

# &lt;metadata&gt;

O elemento [&lt;metadata&gt;](metadata.md) contém meta informações sobre um NCL
documento. Não é utilizado pelo reprodutor NCL para apresentação da aplicação,
mas pode ser usado para outros agentes de usuário NCL.

O elemento [&lt;metadata&gt;](metadata.md) atua como o elemento raiz de uma árvore RDF.

### Exemplos { data-search-exclude }

Este exemplo embute metadados estruturados em RDF/Dublin Core dentro de `<metadata>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/metadata.ncl'}">metadata.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/metadata.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxe { data-search-exclude }

| Elemento | Atributos | Conteúdo | Pai |
| --- | --- | --- | --- |
| [&lt;metadata&gt;](metadata.md) | -- | -- | [&lt;body&gt;](body.md) ou [&lt;context&gt;](context.md) |