---
title: "Elemento &lt;causalConnector&gt;"
---

# &lt;causalConnector&gt;

O elemento [&lt;causalConnector&gt;](causalconnector.md) representa uma relação causal que pode ser usada para criar relacionamentos (elementos [&lt;link&gt;](link.md)) em documentos NCL. Em uma relação causal, uma condição deve ser satisfeita para desencadear uma ação.

Um [&lt;causalConnector&gt;](causalconnector.md) especifica uma relação independentemente de relacionamentos específicos, ou seja, não define quais nós (representados por elementos [&lt;media&gt;](media.md), [&lt;context&gt;](context.md), [&lt;body&gt;](body.md) e [&lt;switch&gt;](switch.md)) irão interagir através da relação. Um elemento [&lt;link&gt;](link.md), por sua vez, representa um relacionamento do tipo definido pelo conector referenciado, interconectando nós distintos. Elos que representam o mesmo tipo de relação entre nós diferentes podem reutilizar o mesmo conector e toda a sua especificação.

Um [&lt;causalConnector&gt;](causalconnector.md) define, por meio de seus elementos filhos, um conjunto de pontos de interface chamados de papéis (*roles*). Um elemento [&lt;link&gt;](link.md) referencia um [&lt;causalConnector&gt;](causalconnector.md) e define um conjunto de ligações (elementos filhos [&lt;bind&gt;](bind.md) do elemento [&lt;link&gt;](link.md)), associando cada extremidade do elo (interface de nó) a um papel do conector referenciado.

As relações em NCL são baseadas em eventos. Um evento NCL é uma ocorrência no tempo que pode ser instantânea ou ter uma duração mensurável. Cada evento define uma máquina de estados mantida pelo exibidor NCL (veja a Figura 1). Além disso, todo evento possui um atributo associado denominado *occurrences*, que contabiliza quantas vezes o evento transita do estado *occurring* para o estado *sleeping* durante a apresentação de um documento. Eventos dos tipos apresentação e atribuição também possuem o atributo *repetitions*, que indica quantas vezes o evento deve ser reiniciado automaticamente (passando de *sleeping* para *occurring*) pelo exibidor NCL. Esse atributo pode receber o valor `"indefinite"`, resultando em um ciclo contínuo de ocorrências até que ocorra uma interrupção externa.

<figure class="ginga-diagram-figure">
<svg class="ginga-diagram ginga-diagram--state-machine" viewBox="0 0 560 270" role="img" aria-label="Máquina de estados de eventos NCL">
  <defs>
    <marker id="sm-arrow-pt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor"></path>
    </marker>
  </defs>
  <ellipse class="ginga-diagram__node" cx="280" cy="42" rx="76" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="280" y="47" text-anchor="middle">paused</text>
  <ellipse class="ginga-diagram__node" cx="96" cy="210" rx="78" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="96" y="215" text-anchor="middle">sleeping</text>
  <ellipse class="ginga-diagram__node" cx="464" cy="210" rx="78" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="464" y="215" text-anchor="middle">occurring</text>
  <path class="ginga-diagram__edge" d="M 152 190 Q 280 128 408 190" marker-end="url(#sm-arrow-pt)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="150" text-anchor="middle">start</text>
  <path class="ginga-diagram__edge" d="M 386 210 L 176 210" marker-end="url(#sm-arrow-pt)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="202" text-anchor="middle">stop | natural end</text>
  <path class="ginga-diagram__edge" d="M 408 230 Q 280 268 152 230" marker-end="url(#sm-arrow-pt)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="262" text-anchor="middle">abort</text>
  <path class="ginga-diagram__edge" d="M 436 184 L 324 66" marker-end="url(#sm-arrow-pt)"></path>
  <text class="ginga-diagram__edge-label" x="348" y="128" text-anchor="end">pause</text>
  <path class="ginga-diagram__edge" d="M 342 56 L 454 176" marker-end="url(#sm-arrow-pt)"></path>
  <text class="ginga-diagram__edge-label" x="414" y="114" text-anchor="start">resume</text>
  <path class="ginga-diagram__edge" d="M 224 58 L 110 180" marker-end="url(#sm-arrow-pt)"></path>
  <text class="ginga-diagram__edge-label" x="150" y="108" text-anchor="end">stop | abort</text>
</svg>
<figcaption>Figura 1: Máquina de estados de eventos NCL.</figcaption>
</figure>

O perfil NCL 3.0 EDTV define os seguintes tipos de eventos:

- **evento de apresentação**: definido pela apresentação de um subconjunto de unidades de informação do conteúdo de um objeto de mídia. Os eventos de apresentação são especificados em NCL em elementos [&lt;area&gt;](area.md) ou nos próprios nós de mídia (em toda a âncora de conteúdo). Eventos de apresentação também podem ser definidos em nós compostos (representados por elementos [&lt;body&gt;](body.md), [&lt;context&gt;](context.md) ou [&lt;switch&gt;](switch.md)), representando a apresentação de unidades de informação de qualquer nó dentro do nó composto;

- **evento de seleção**: definido pela seleção de um subconjunto de unidades de informação do conteúdo de um objeto de mídia em apresentação. Os eventos de seleção são especificados em NCL em elementos [&lt;area&gt;](area.md) ou nos próprios nós de mídia (em toda a âncora de conteúdo);

- **evento de atribuição**: definido pela atribuição de um valor a uma propriedade de um nó (representado por um elemento [&lt;media&gt;](media.md), [&lt;body&gt;](body.md) ou [&lt;context&gt;](context.md)), que deve ser declarada em um elemento filho [&lt;property&gt;](property.md) do nó; e

- **evento de composição**: definido pela apresentação da estrutura de um nó composto (representado por um elemento [&lt;body&gt;](body.md), [&lt;context&gt;](context.md) ou [&lt;switch&gt;](switch.md)). Eventos de composição são usados para apresentar o mapa de composição (organização do nó composto). Essa funcionalidade é opcional nos perfis EDTV/BDTV.

### Exemplos { data-search-exclude }

Este exemplo declara um `<causalConnector>` `onBeginStart` que inicia uma mídia quando outra começa.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/causalConnector.ncl'}">causalConnector.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/causalConnector.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxe { data-search-exclude }

| Elemento | Atributos | Conteúdo | Pai |
| --- | --- | --- | --- |
| [&lt;causalConnector&gt;](causalconnector.md) | <u>*id*</u> | ([&lt;connectorParam&gt;](connectorparam.md)*, ([&lt;simpleCondition&gt;](simplecondition.md) &#124; [&lt;compoundCondition&gt;](compoundcondition.md)), ([&lt;simpleAction&gt;](simpleaction.md) &#124; [&lt;compoundAction&gt;](compoundaction.md))) | [&lt;connectorBase&gt;](connectorbase.md) |

### Atributos { data-search-exclude }

| Nome | Valor | Descrição |
| --- | --- | --- |
| *id* | Pode receber qualquer valor de string que comece com uma letra ou sublinhado e que contenha apenas letras, dígitos, `"."` e `"_"`. | O atributo *id* identifica exclusivamente o elemento dentro de um documento. |
