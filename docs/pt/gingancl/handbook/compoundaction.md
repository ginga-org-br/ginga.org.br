---
title: "Elemento &lt;compoundAction&gt;"
---

# &lt;compoundAction&gt;

O elemento [&lt;compoundAction&gt;](compoundaction.md) define uma expressão lógica entre seus
elementos filhos ([&lt;simpleAction&gt;](simpleaction.md), [&lt;compoundAction&gt;](compoundaction.md)) por meio de um
atributo do operador que pode receber o valor "par" ou "seq".

Ações compostas paralelas ("par") e sequenciais ("seq") especificam que o
a execução das ações será realizada em qualquer ordem ou em uma ordem específica,
respectivamente.  Quando o operador sequencial é utilizado, as ações devem ser disparadas
na ordem especificada.  Entretanto, uma ação não precisa esperar o
anterior para ser concluído.

Um atributo *delay* também pode ser definido especificando que o composto
a ação deve ser aplicada após o atraso especificado.

### Exemplos { data-search-exclude }

Este exemplo executa múltiplas ações em paralelo usando `<compoundAction>` quando uma condição é satisfeita.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/compoundAction.ncl'}">compoundAction.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/compoundAction.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxe { data-search-exclude }

| Elemento | Atributos | Conteúdo | Pai |
| --- | --- | --- | --- |
| [&lt;compoundAction&gt;](compoundaction.md) | <u>*operador*</u>, *atraso* | ([&lt;simpleAction&gt;](simpleaction.md) &#124; [&lt;compoundAction&gt;](compoundaction.md))+ | [&lt;causalConnector&gt;](causalconnector.md) ou [&lt;compoundAction&gt;](compoundaction.md) |

### Atributos { data-search-exclude }

| Nome | Valor | Descrição |
| --- | --- | --- |
| *operador* | "seq" ou "par". O valor padrão é "par". | O *operador* define a ordem em que as ações devem ser aplicadas nos elementos filhos [&lt;compoundAction&gt;](compoundaction.md). |
| *atraso* | <p>O atributo *delay* deve ser especificado de acordo com uma das seguintes sintaxes:</p><ol><li>"Horas:Minutos:Segundos.Fraction", onde "Horas" é um número inteiro no intervalo \[0,23\], "Minutos" é um número inteiro no intervalo \[0,59\], "Segundos" é um número inteiro no intervalo \[0,59\] e "Fraction" é um número inteiro positivo,</li><li>Seconds"s", onde "Seconds" é um número real positivo.</li></ol><p>O valor padrão é "0s".</p> | O atributo *delay* define um atraso de tempo a ser esperado antes de acionar o [&lt;compoundAction&gt;](compoundaction.md) |
