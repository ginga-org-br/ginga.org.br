---
title: "Elemento &lt;port&gt;"
---

# &lt;port&gt;

Nodos compuestos de NCL, representados por [&lt;body&gt;](body.md), [&lt;context&gt;](context.md) y
[&lt;switch&gt;](switch.md) elementos, encapsula sus componentes secundarios.  Interfaces de
Los componentes secundarios no son visibles para las relaciones definidas fuera del
nodo compuesto, a menos que estas interfaces estén externalizadas, utilizando el
[&lt;port&gt;](port.md) o [&lt;switchPort&gt;](switchport.md) elementos.

El elemento [&lt;port&gt;](port.md) especifica un puerto de nodo compuesto con su respectivo
mapeo a una interfaz (*atributo de interfaz*) de uno de sus
componentes (especificados por el atributo *componente*).  Como de costumbre, si el
El atributo *interfaz* no está especificado, //todo el contenido
anclaje// se supone.

### Ejemplos { data-search-exclude }

Este ejemplo expone dos puntos de entrada en el cuerpo del documento mediante elementos `<port>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/port.ncl'}">port.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/port.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;port&gt;](port.md) | <u>*id*</u>, <u>*componente*</u>, *interfaz* | -- | [&lt;context&gt;](context.md) o [&lt;body&gt;](body.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *identificación* | Puede recibir cualquier valor de cadena que comience con una letra o un guión bajo y que solo contenga letras, dígitos, `"."` y `"_"`. | El atributo *id* identifica de forma única el elemento dentro de un documento. |
| *componente* | IDREF. | El atributo *componente* identifica un elemento hijo de la composición, que puede ser un objeto multimedia u otro objeto compuesto, a través de su valor *id*. |
| *interfaz* | <p>String.</p><p>El valor predeterminado es el ancla de contenido completo.</p> | El atributo *interface* identifica de forma única una interfaz ([&lt;area&gt;](area.md), [&lt;property&gt;](property.md), [&lt;port&gt;](port.md) o [&lt;switchPort&gt;](switchport.md)) de un elemento secundario de la composición, a través de su valor *id* o *name*.  El valor predeterminado es todo el ancla de contenido del componente al que se hace referencia. |