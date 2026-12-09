---
title: "Elemento &lt;bindRule&gt;"
---

# &lt;bindRule&gt;

O elemento [&lt;bindRule&gt;](bindrule.md) associa uma regra a um componente de um
Elemento [&lt;switch&gt;](switch.md) ou [&lt;descriptorSwitch&gt;](descriptorswitch.md), através de sua regra e
atributos constituintes, respectivamente.

### Exemplos { data-search-exclude }

Este exemplo associa uma regra de teste a uma alternativa de `<switch>` usando `<bindRule>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindRule.ncl'}">bindRule.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindRule.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxe { data-search-exclude }

| Elemento | Atributos | Conteúdo | Pai |
| --- | --- | --- | --- |
| [&lt;bindRule&gt;](bindrule.md) | <u>*constituinte*</u>, <u>*regra*</u> | -- | [&lt;switch&gt;](switch.md) ou [&lt;descriptorSwitch&gt;](descriptorswitch.md) |

### Atributos { data-search-exclude }

| Nome | Valor | Descrição |
| --- | --- | --- |
| *constituinte* | IDREF. | O atributo *constituent* identifica exclusivamente um elemento filho do elemento [&lt;switch&gt;](switch.md) ou [&lt;descriptorSwitch&gt;](descriptorswitch.md), por meio de seu valor *id*. |
| *regra* | IDREF. | O atributo *rule* identifica exclusivamente uma regra definida por um elemento [&lt;rule&gt;](rule.md) ou *compositeRule*, através de seu valor *id*. |