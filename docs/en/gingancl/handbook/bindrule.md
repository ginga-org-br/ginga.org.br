---
title: "Element &lt;bindRule&gt;"
---

# &lt;bindRule&gt;

The [&lt;bindRule&gt;](bindrule.md) element associates a rule with a component of a
[&lt;switch&gt;](switch.md) or [&lt;descriptorSwitch&gt;](descriptorswitch.md) element, through its rule and
constituent attributes, respectively.

### Examples { data-search-exclude }

This example maps a test rule to a switch alternative using `<bindRule>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindRule.ncl'}">bindRule.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindRule.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;bindRule&gt;](bindrule.md) | <u>*constituent*</u>, <u>*rule*</u> | -- | [&lt;switch&gt;](switch.md) or [&lt;descriptorSwitch&gt;](descriptorswitch.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *constituent* | IDREF. | The *constituent* attribute uniquely identifies a child element of the [&lt;switch&gt;](switch.md) or [&lt;descriptorSwitch&gt;](descriptorswitch.md) element, through its *id* value. |
| *rule* | IDREF. | The *rule* attribute uniquely identifies a rule defined by a [&lt;rule&gt;](rule.md) or *compositeRule* element, through its *id* value. |
