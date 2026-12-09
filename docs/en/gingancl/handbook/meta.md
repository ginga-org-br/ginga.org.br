---
title: "Element &lt;meta&gt;"
---

# &lt;meta&gt;

The [&lt;meta&gt;](meta.md) element contains meta information about an NCL document. It
is notused by the NCL player for the application presentation, but can be
used for other NCL user agents.

The [&lt;meta&gt;](meta.md) element specifies a single property-value pair.

### Examples { data-search-exclude }

This example attaches document metadata key-value pairs using `<meta>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/meta.ncl'}">meta.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/meta.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;meta&gt;](meta.md) | <u>*name*</u>, <u>*content*</u> | -- | [&lt;body&gt;](body.md) or [&lt;context&gt;](context.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *name* | String. | Meta-data name. |
| *content* | String. | Meta-data value. |
