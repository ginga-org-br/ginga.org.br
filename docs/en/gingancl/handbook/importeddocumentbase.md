---
title: "Element &lt;importedDocumentBase&gt;"
---

# &lt;importedDocumentBase&gt;

Explore the `<importedDocumentBase>` example below:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/importedDocumentBase.ncl'}">importedDocumentBase.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/importedDocumentBase.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

The [&lt;importedDocumentBase&gt;](importeddocumentbase.md) element specifies a set of imported NCL
documents.

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;importedDocumentBase&gt;](importeddocumentbase.md) | *id* | ([&lt;importNCL&gt;](importncl.md))+ | [&lt;head&gt;](head.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *id* | It may receive any string value that begins with a letter or an underscore and that only contains letters, digits, `"."`, and `"_"`. | The *id* attribute uniquely identifies the element within a document. |
