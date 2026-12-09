---
title: "Element &lt;compositeRule&gt;"
---

# &lt;compositeRule&gt;

The [&lt;compositeRule&gt;](compositerule.md) element defines a logical expression among its
child elements ([&lt;rule&gt;](rule.md) and [&lt;compositeRule&gt;](compositerule.md)) by means of a Boolean
operator attribute.

### Examples { data-search-exclude }

This example combines two test rules with an `and` operator inside a `<compositeRule>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/compositeRule.ncl'}">compositeRule.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/compositeRule.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;compositeRule&gt;](compositerule.md) | <u>*id*</u>, <u>*operator*</u> | ([&lt;compositeRule&gt;](compositerule.md) &#124; [&lt;rule&gt;](rule.md))+ | [&lt;ruleBase&gt;](rulebase.md) or [&lt;compositeRule&gt;](compositerule.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *id* | It may receive any string value that begins with a letter or an underscore and that only contains letters, digits, `"."`, and `"_"`. | The *id* attribute uniquely identifies the element within a document. |
| *operator* | "and" or "or". | The *operator* attribute defines a logical expression among the child elements of the [&lt;compositeRule&gt;](compositerule.md) element. |
