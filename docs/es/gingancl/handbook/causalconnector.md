---
title: "Elemento &lt;causalConnector&gt;"
---

# &lt;causalConnector&gt;

El elemento [&lt;causalConnector&gt;](causalconnector.md) representa una relación causal que puede utilizarse para crear relaciones (elementos [&lt;link&gt;](link.md)) en documentos NCL. En una relación causal, una condición debe cumplirse para desencadenar una acción.

Un [&lt;causalConnector&gt;](causalconnector.md) especifica una relación de forma independiente de relaciones concretas, es decir, no indica qué nodos (representados por elementos [&lt;media&gt;](media.md), [&lt;context&gt;](context.md), [&lt;body&gt;](body.md) y [&lt;switch&gt;](switch.md)) interactuarán mediante la relación. Un elemento [&lt;link&gt;](link.md), a su vez, representa una relación del tipo definido por su conector referenciado, interconectando diferentes nodos. Los enlaces que representan el mismo tipo de relación entre nodos distintos pueden reutilizar el mismo conector y toda su especificación.

Un [&lt;causalConnector&gt;](causalconnector.md) define, a través de sus elementos hijos, un conjunto de puntos de interfaz denominados roles. Un elemento [&lt;link&gt;](link.md) hace referencia a un [&lt;causalConnector&gt;](causalconnector.md) y define un conjunto de asociaciones (elementos hijos [&lt;bind&gt;](bind.md) del elemento [&lt;link&gt;](link.md)), vinculando cada extremo del enlace (interfaz de nodo) con un rol del conector referenciado.

Las relaciones en NCL se basan en eventos. Un evento NCL es una ocurrencia en el tiempo que puede ser instantánea o tener una duración medible. Cada evento define una máquina de estados mantenida por el reproductor NCL (véase la Figura 1). Además, todo evento tiene un atributo asociado llamado *occurrences*, que cuenta cuántas veces el evento pasa del estado *occurring* al estado *sleeping* durante la presentación de un documento. Los eventos de presentación y atribución también disponen del atributo *repetitions*, que indica cuántas veces el evento será reiniciado automáticamente (pasando de *sleeping* a *occurring*) por el reproductor NCL. Este atributo puede contener el valor `"indefinite"`, generando un bucle continuo hasta una interrupción externa.

<figure class="ginga-diagram-figure">
<svg class="ginga-diagram ginga-diagram--state-machine" viewBox="0 0 560 270" role="img" aria-label="Máquina de estados de eventos NCL">
  <defs>
    <marker id="sm-arrow-es" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor"></path>
    </marker>
  </defs>
  <ellipse class="ginga-diagram__node" cx="280" cy="42" rx="76" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="280" y="47" text-anchor="middle">paused</text>
  <ellipse class="ginga-diagram__node" cx="96" cy="210" rx="78" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="96" y="215" text-anchor="middle">sleeping</text>
  <ellipse class="ginga-diagram__node" cx="464" cy="210" rx="78" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="464" y="215" text-anchor="middle">occurring</text>
  <path class="ginga-diagram__edge" d="M 152 190 Q 280 128 408 190" marker-end="url(#sm-arrow-es)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="150" text-anchor="middle">start</text>
  <path class="ginga-diagram__edge" d="M 386 210 L 176 210" marker-end="url(#sm-arrow-es)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="202" text-anchor="middle">stop | natural end</text>
  <path class="ginga-diagram__edge" d="M 408 230 Q 280 268 152 230" marker-end="url(#sm-arrow-es)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="262" text-anchor="middle">abort</text>
  <path class="ginga-diagram__edge" d="M 436 184 L 324 66" marker-end="url(#sm-arrow-es)"></path>
  <text class="ginga-diagram__edge-label" x="348" y="128" text-anchor="end">pause</text>
  <path class="ginga-diagram__edge" d="M 342 56 L 454 176" marker-end="url(#sm-arrow-es)"></path>
  <text class="ginga-diagram__edge-label" x="414" y="114" text-anchor="start">resume</text>
  <path class="ginga-diagram__edge" d="M 224 58 L 110 180" marker-end="url(#sm-arrow-es)"></path>
  <text class="ginga-diagram__edge-label" x="150" y="108" text-anchor="end">stop | abort</text>
</svg>
<figcaption>Figura 1: Máquina de estados de eventos NCL.</figcaption>
</figure>

El perfil NCL 3.0 EDTV define los siguientes tipos de eventos:

- **evento de presentación**: definido por la presentación de un subconjunto de unidades de información del contenido de un objeto multimedia. Los eventos de presentación se especifican en NCL en elementos [&lt;area&gt;](area.md) o en los propios nodos de medios (en toda su ancla de contenido). También pueden definirse en nodos compuestos (representados por elementos [&lt;body&gt;](body.md), [&lt;context&gt;](context.md) o [&lt;switch&gt;](switch.md)), representando la presentación de unidades de información de cualquier nodo dentro del nodo compuesto;

- **evento de selección**: definido por la selección de un subconjunto de unidades de información del contenido de un objeto multimedia en presentación. Se especifican en elementos [&lt;area&gt;](area.md) o en los propios nodos de medios (en toda su ancla de contenido);

- **evento de atribución**: definido por la asignación de un valor a una propiedad de un nodo (representado por un elemento [&lt;media&gt;](media.md), [&lt;body&gt;](body.md) o [&lt;context&gt;](context.md)), que debe declararse en un elemento hijo [&lt;property&gt;](property.md) del nodo; y

- **evento de composición**: definido por la presentación de la estructura de un nodo compuesto (representado por un elemento [&lt;body&gt;](body.md), [&lt;context&gt;](context.md) o [&lt;switch&gt;](switch.md)). Los eventos de composición se utilizan para presentar el mapa compuesto (organización del nodo compuesto). Esta funcionalidad es opcional en los perfiles EDTV/BDTV.

### Ejemplos { data-search-exclude }

Este ejemplo declara un `<causalConnector>` `onBeginStart` que inicia un medio cuando comienza otro.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/causalConnector.ncl'}">causalConnector.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/causalConnector.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;causalConnector&gt;](causalconnector.md) | <u>*id*</u> | ([&lt;connectorParam&gt;](connectorparam.md)*, ([&lt;simpleCondition&gt;](simplecondition.md) &#124; [&lt;compoundCondition&gt;](compoundcondition.md)), ([&lt;simpleAction&gt;](simpleaction.md) &#124; [&lt;compoundAction&gt;](compoundaction.md))) | [&lt;connectorBase&gt;](connectorbase.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *id* | Puede recibir cualquier valor de cadena que comience con una letra o un guión bajo y que solo contenga letras, dígitos, `"."` y `"_"`. | El atributo *id* identifica de forma única el elemento dentro de un documento. |
