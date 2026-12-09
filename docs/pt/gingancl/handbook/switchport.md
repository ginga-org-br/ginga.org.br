---
title: "Elemento &lt;switchPort&gt;"
---

# &lt;switchPort&gt;

O elemento [&lt;switchPort&gt;](switchport.md) define um mapeamento para um subconjunto do
[&lt;switch&gt;](switch.md) componentes do elemento.  Todas as referências a um switch interno
componente deve ser feito através de um elemento [&lt;switchPort&gt;](switchport.md) ou, por padrão,
ao elemento [&lt;switch&gt;](switch.md) sem especificar nenhum [&lt;switchPort&gt;](switchport.md). Em
neste último caso, considera-se como se a referência fosse feita a um incumprimento
[&lt;switchPort&gt;](switchport.md) que contém elementos de mapeamento para cada objeto filho do
switch e referindo-se a todas as suas âncoras de conteúdo.

### Exemplos { data-search-exclude }

Este exemplo expõe uma interface externa em um `<switch>` usando `<switchPort>` e `<mapping>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/switchPort.ncl'}">switchPort.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/switchPort.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxe { data-search-exclude }

| Elemento | Atributos | Conteúdo | Pai |
| --- | --- | --- | --- |
| [&lt;switchPort&gt;](switchport.md) | <u>*id*</u> | [&lt;mapping&gt;](mapping.md)+ | [&lt;switch&gt;](switch.md) |

### Atributos { data-search-exclude }

| Nome | Valor | Descrição |
| --- | --- | --- |
| *id* | Pode receber qualquer valor de string que comece com uma letra ou sublinhado e que contenha apenas letras, dígitos, `"."` e `"_"`. | O atributo *id* identifica exclusivamente o elemento dentro de um documento. |