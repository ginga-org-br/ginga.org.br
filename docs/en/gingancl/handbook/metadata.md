---
title: "Element &lt;metadata&gt;"
---

# &lt;metadata&gt;

The [&lt;metadata&gt;](metadata.md) element contains meta information about an NCL
document. It is not used by the NCL player for the application presentation,
but can be used for other NCL user agents.

The [&lt;metadata&gt;](metadata.md) element acts as the root element of an RDF tree.

### Examples { data-search-exclude }

This example embeds structured RDF/Dublin Core metadata inside `<metadata>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/metadata.ncl'}">metadata.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/metadata.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;metadata&gt;](metadata.md) | -- | -- | [&lt;body&gt;](body.md) or [&lt;context&gt;](context.md) |
