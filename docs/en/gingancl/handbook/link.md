---
title: "Element &lt;link&gt;"
---

# &lt;link&gt;

The [&lt;link&gt;](link.md) element defines a relationship among media and composite
objects.

A [&lt;link&gt;](link.md) element may have an *id* attribute, which uniquely
identifies the element within a document, and must have an
*xconnector* attribute, which refers to a connector URI.

The referred [&lt;causalConnector&gt;](causalconnector.md) element defines the relation without
specifying who plays the relation roles.  Who plays is defined using
[&lt;bind&gt;](bind.md) elements, children of the [&lt;link&gt;](link.md) element.

### Examples { data-search-exclude }

This example connects two media objects through a `<link>` referencing a causal connector.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/link.ncl'}">link.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/link.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;link&gt;](link.md) | *id*, <u>*xconnector*</u> | ([&lt;linkParam&gt;](linkparam.md)*, [&lt;bind&gt;](bind.md)+) | [&lt;body&gt;](body.md) or [&lt;context&gt;](context.md) or [&lt;switch&gt;](switch.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *id* | It may receive any string value that begins with a letter or an underscore and that only contains letters, digits, "." and "_". | The *id* attribute uniquely identifies the element within a document. |
| *xconnector* | <p>String.</p><p>The value must have the format:</p><ol><li>"alias#connector_id", or "documentURI_value#connector_id", for connectors defined in an external imported document, or</li><li>"connector_id", the connector *id* for connectors defined in the document itself.</li></ol> | The *xconnector* attribute refers to a connector defined as a descendant element of the [&lt;connectorBase&gt;](connectorbase.md) in an external imported document. |
