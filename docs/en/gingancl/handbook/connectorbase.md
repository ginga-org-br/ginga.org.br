---
title: "Element &lt;connectorBase&gt;"
---

# &lt;connectorBase&gt;

Explore the `<connectorBase>` example below:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/connectorBase.ncl'}">connectorBase.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/connectorBase.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

The [&lt;connectorBase&gt;](connectorbase.md) element groups relations defined using connectors.

Connectors can be directly defined in [&lt;connectorBase&gt;](connectorbase.md) element that is
child of the [&lt;head&gt;](head.md) element of an NCL application.  However, since the
definition of connectors may be difficult for non-expert users, the idea is
to have experts defining connectors, storing them in libraries (connector
bases) that may be imported, and making them available to others for
creating links.

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;connectorBase&gt;](connectorbase.md) | *id* | ([&lt;importBase&gt;](importbase.md) &#124; [&lt;causalConnector&gt;](causalconnector.md))* | [&lt;head&gt;](head.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *id* | It may receive any string value that begins with a letter or an underscore and that only contains letters, digits, `"."`, and `"_"`. | The *id* attribute uniquely identifies the element within a document. |
