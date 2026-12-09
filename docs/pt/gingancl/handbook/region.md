---
title: "Elemento &lt;region&gt;"
---

# &lt;region&gt;

O elemento [&lt;region&gt;](region.md) define os valores iniciais para as propriedades *left*, *right*, *top*, *bottom*, *height*, *width* e *zIndex* de um elemento [&lt;media&gt;](media.md) que o referencia indiretamente por meio de um elemento [&lt;descriptor&gt;](descriptor.md).

A posição de uma região, especificada por seus atributos *top*, *bottom*, *left* e *right*, é sempre relativa à geometria pai, definida pelo elemento [&lt;region&gt;](region.md) pai ou pela área total do dispositivo no caso de regiões de primeiro nível de aninhamento.

Os atributos *top* e *left* são os atributos principais de posicionamento de região. Eles posicionam o canto superior esquerdo da região na distância especificada a partir da borda superior esquerda da região pai (ou da borda superior esquerda do dispositivo no caso da região mais externa). Em alguns casos, definir explicitamente os atributos *bottom* e *right* é útil: seus valores indicam a distância entre o canto inferior direito da região e o canto inferior direito da região pai (ou a borda inferior direita do dispositivo no caso da região mais externa).

<figure class="ginga-diagram-figure">
<svg class="ginga-diagram ginga-diagram--region" viewBox="0 0 460 310" role="img" aria-label="Geometria de posicionamento de região NCL">
  <defs>
    <marker id="reg-arrow-pt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor"></path>
    </marker>
  </defs>
  <rect class="ginga-diagram__parent-box" x="96" y="48" width="344" height="246"></rect>
  <rect class="ginga-diagram__child-box" x="212" y="132" width="114" height="82"></rect>
  <line class="ginga-diagram__guide" x1="212" y1="48" x2="212" y2="132"></line>
  <line class="ginga-diagram__guide" x1="326" y1="48" x2="326" y2="132"></line>
  <line class="ginga-diagram__guide" x1="96" y1="132" x2="212" y2="132"></line>
  <line class="ginga-diagram__guide" x1="96" y1="214" x2="212" y2="214"></line>
  <line class="ginga-diagram__dim" x1="96" y1="16" x2="96" y2="38"></line>
  <line class="ginga-diagram__dim" x1="212" y1="16" x2="212" y2="38"></line>
  <line class="ginga-diagram__dim" x1="326" y1="16" x2="326" y2="38"></line>
  <line class="ginga-diagram__dim" x1="440" y1="16" x2="440" y2="38"></line>
  <line class="ginga-diagram__dim" x1="96" y1="27" x2="132" y2="27"></line>
  <line class="ginga-diagram__dim" x1="176" y1="27" x2="210" y2="27" marker-end="url(#reg-arrow-pt)"></line>
  <text class="ginga-diagram__edge-label" x="154" y="32" text-anchor="middle">left</text>
  <line class="ginga-diagram__dim" x1="214" y1="27" x2="238" y2="27" marker-start="url(#reg-arrow-pt)"></line>
  <line class="ginga-diagram__dim" x1="300" y1="27" x2="324" y2="27" marker-end="url(#reg-arrow-pt)"></line>
  <text class="ginga-diagram__edge-label" x="269" y="32" text-anchor="middle">width</text>
  <line class="ginga-diagram__dim" x1="328" y1="27" x2="356" y2="27" marker-start="url(#reg-arrow-pt)"></line>
  <line class="ginga-diagram__dim" x1="406" y1="27" x2="440" y2="27"></line>
  <text class="ginga-diagram__edge-label" x="381" y="32" text-anchor="middle">right</text>
  <line class="ginga-diagram__dim" x1="38" y1="48" x2="62" y2="48"></line>
  <line class="ginga-diagram__dim" x1="38" y1="132" x2="62" y2="132"></line>
  <line class="ginga-diagram__dim" x1="38" y1="214" x2="62" y2="214"></line>
  <line class="ginga-diagram__dim" x1="38" y1="294" x2="62" y2="294"></line>
  <line class="ginga-diagram__dim" x1="50" y1="48" x2="50" y2="74"></line>
  <line class="ginga-diagram__dim" x1="50" y1="104" x2="50" y2="130" marker-end="url(#reg-arrow-pt)"></line>
  <text class="ginga-diagram__edge-label" x="50" y="95" text-anchor="middle">top</text>
  <line class="ginga-diagram__dim" x1="50" y1="134" x2="50" y2="156" marker-start="url(#reg-arrow-pt)"></line>
  <line class="ginga-diagram__dim" x1="50" y1="188" x2="50" y2="212" marker-end="url(#reg-arrow-pt)"></line>
  <text class="ginga-diagram__edge-label" x="50" y="177" text-anchor="middle">height</text>
  <line class="ginga-diagram__dim" x1="50" y1="216" x2="50" y2="238" marker-start="url(#reg-arrow-pt)"></line>
  <line class="ginga-diagram__dim" x1="50" y1="268" x2="50" y2="294"></line>
  <text class="ginga-diagram__edge-label" x="50" y="258" text-anchor="middle">bottom</text>
  <text class="ginga-diagram__node-label" x="269" y="178" text-anchor="middle">region</text>
  <text class="ginga-diagram__parent-label" x="269" y="266" text-anchor="middle">região pai</text>
</svg>
</figure>

As regiões filhas não podem ficar fora da área estabelecida por suas regiões pai.

O atributo *zIndex* especifica a precedência de sobreposição da região, onde regiões com maiores valores de *zIndex* são empilhadas sobre regiões com valores menores de *zIndex*.

### Exemplos { data-search-exclude }

Este exemplo aninha uma `<region>` filha dentro de uma `<region>` pai usando coordenadas percentuais relativas.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/region.ncl'}">region.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/region.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxe { data-search-exclude }

| Elemento | Atributos | Conteúdo | Pai |
| --- | --- | --- | --- |
| [&lt;region&gt;](region.md) | <u>*id*</u>, *title*, *left*, *right*, *top*, *bottom*, *height*, *width*, *zIndex* | ([&lt;region&gt;](region.md))* | [&lt;regionBase&gt;](regionbase.md) ou [&lt;region&gt;](region.md) |

### Atributos { data-search-exclude }

| Nome | Valor | Descrição |
| --- | --- | --- |
| *id* | Pode receber qualquer valor de string que comece com uma letra ou um sublinhado e que contenha apenas letras, dígitos, `"."` e `"_"`. | O atributo *id* identifica exclusivamente o elemento dentro de um documento. |
| *title* | String. | O atributo *title* contém informações consultivas. Os valores do atributo *title* podem ser renderizados pelos agentes de usuário de várias maneiras. |
| *left* | <p>Um número real no intervalo \[0,100\] terminando com o caractere `"%"` (por exemplo, "30%"), ou um inteiro positivo especificando o valor do atributo em pixels. Para valores em pixels, o qualificador de unidade "px" pode ser omitido.</p><p>O valor padrão é "0%", se o valor do atributo não puder ser calculado a partir dos atributos *width* e *right*.</p> | Posição esquerda do conteúdo relativa à sua região pai (ou ao dispositivo no caso da região mais externa), expressa como uma porcentagem da dimensão *width* da região pai (ou da largura do dispositivo no caso da região mais externa), ou como um valor absoluto. Posiciona o lado esquerdo da região na distância especificada a partir da borda esquerda da região pai (ou da borda esquerda do dispositivo no caso da região mais externa). |
| *right* | <p>Um número real no intervalo \[0,100\] terminando com o caractere `"%"` (por exemplo, "30%"), ou um inteiro positivo especificando o valor do atributo em pixels. Para valores em pixels, o qualificador de unidade "px" pode ser omitido.</p><p>O valor padrão é "0%", se o valor do atributo não puder ser calculado a partir dos atributos *width* e *left*.</p> | Posição direita do conteúdo relativa à sua região pai (ou ao dispositivo no caso da região mais externa), expressa como uma porcentagem da dimensão *width* da região pai (ou da largura do dispositivo no caso da região mais externa), ou como um valor absoluto. Posiciona o lado direito da região na distância especificada a partir da borda direita da região pai (ou da borda direita do dispositivo no caso da região mais externa). |
| *top* | <p>Um número real no intervalo \[0,100\] terminando com o caractere `"%"` (por exemplo, "30%"), ou um inteiro positivo especificando o valor do atributo em pixels. Para valores em pixels, o qualificador de unidade "px" pode ser omitido.</p><p>O valor padrão é "0%", se o valor do atributo não puder ser calculado a partir dos atributos *height* e *bottom*.</p> | Posição superior do conteúdo relativa à sua região pai (ou ao dispositivo no caso da região mais externa), expressa como uma porcentagem da dimensão *height* da região pai (ou da altura do dispositivo no caso da região mais externa), ou como um valor absoluto. Posiciona o topo da região na distância especificada a partir da borda superior da região pai (ou da borda superior do dispositivo no caso da região mais externa). |
| *bottom* | <p>Um número real no intervalo \[0,100\] terminando com o caractere `"%"` (por exemplo, "30%"), ou um inteiro positivo especificando o valor do atributo em pixels. Para valores em pixels, o qualificador de unidade "px" pode ser omitido.</p><p>O valor padrão é "0%", se o valor do atributo não puder ser calculado a partir dos atributos *height* e *top*.</p> | Posição inferior do conteúdo relativa à sua região pai (ou ao dispositivo no caso da região mais externa), expressa como uma porcentagem da dimensão *height* da região pai (ou da altura do dispositivo no caso da região mais externa), ou como um valor absoluto. Posiciona a base da região na distância especificada a partir da borda inferior da região pai (ou da borda inferior do dispositivo no caso da região mais externa). |
| *height* | <p>Um número real no intervalo \[0,100\] terminando com o caractere `"%"` (por exemplo, "30%"), ou um inteiro positivo especificando o valor do atributo em pixels. Para valores em pixels, o qualificador de unidade "px" pode ser omitido.</p><p>O valor padrão é "100%" da dimensão *height* da região pai (ou da altura do dispositivo no caso da região mais externa).</p> | Altura do conteúdo a ser exibido, expressa como uma porcentagem da dimensão *height* da região pai (ou da altura do dispositivo no caso da região mais externa), ou como um valor absoluto. |
| *width* | <p>Um número real no intervalo \[0,100\] terminando com o caractere `"%"` (por exemplo, "30%"), ou um inteiro positivo especificando o valor do atributo em pixels. Para valores em pixels, o qualificador de unidade "px" pode ser omitido.</p><p>O valor padrão é "100%" da dimensão *width* da região pai (ou da largura do dispositivo no caso da região mais externa).</p> | Largura do conteúdo a ser exibido, expressa como uma porcentagem da dimensão *width* da região pai (ou da largura do dispositivo no caso da região mais externa), ou como um valor absoluto. |
| *zIndex* | <p>Um número inteiro no intervalo \[0,255\].</p><p>O valor padrão é 0.</p> | O atributo *zIndex* especifica a precedência de superposição, onde objetos com maiores valores de *zIndex* são empilhados sobre objetos com menores valores de *zIndex*. |
