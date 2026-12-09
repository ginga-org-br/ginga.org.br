---
title: "Elemento &lt;bindParam&gt;"
---

# &lt;bindParam&gt;

O elemento [&lt;bindParam&gt;](bindparam.md) é usado para atribuir um valor a um parâmetro
definido pelo elemento [&lt;connectorParam&gt;](connectorparam.md) do [&lt;causalConnector&gt;](causalconnector.md)
elemento referido pelo elemento pai [&lt;link&gt;](link.md).  O escopo do
o valor atribuído é limitado ao elemento pai [&lt;bind&gt;](bind.md).

Em um elemento [&lt;bindParam&gt;](bindparam.md) o atributo *name* refere-se ao nome
de um parâmetro de conector, enquanto o atributo *value* define um valor
a ser atribuído ao respectivo parâmetro.

### Exemplos { data-search-exclude }

Este exemplo passa um parâmetro de atraso para um `<bind>` específico usando `<bindParam>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindParam.ncl'}">bindParam.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bindParam.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxe { data-search-exclude }

| Elemento | Atributos | Conteúdo | Pai |
| --- | --- | --- | --- |
| [&lt;bindParam&gt;](bindparam.md) | <u>*nome*</u>, <u>*valor*</u> | -- | [&lt;bind&gt;](bind.md) |

### Atributos { data-search-exclude }

| Nome | Valor | Descrição |
| --- | --- | --- |
| *nome* | Pode receber qualquer valor de string que comece com uma letra ou sublinhado e que contenha apenas letras, dígitos, `"."` e `"_"`. | O atributo *name* identifica exclusivamente o parâmetro dentro do referido elemento [&lt;causalConnector&gt;](causalconnector.md). |
| *valor* | Depende do parâmetro definido pelo elemento [&lt;connectorParam&gt;](connectorparam.md). | O atributo *value* identifica exclusivamente o parâmetro dentro do elemento [&lt;causalConnector&gt;](causalconnector.md) referido. |