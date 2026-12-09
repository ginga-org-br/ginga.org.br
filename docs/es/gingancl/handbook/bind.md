---
title: "Elemento &lt;bind&gt;"
---

# &lt;bind&gt;

El elemento [&lt;bind&gt;](bind.md) permite asociar una interfaz de un objeto con un
función de conector.

Si el rol del conector referido proviene de un elemento [&lt;simpleAction&gt;](simpleaction.md)
cuyo *eventType* es igual a "atribución", y cuyo
*actionType* es igual a "inicio", y si el valor especificado es
`"$anyName"`, el valor asignado se recupera de la propiedad asociada
con el rol "anyName" y definido por un elemento secundario [&lt;bind&gt;](bind.md) en el
mismo elemento [&lt;link&gt;](link.md).  Si este valor no se puede recuperar, no hay atribución
está hecho.

### Ejemplos { data-search-exclude }

Este ejemplo usa `<bind>` para asociar componentes de medios a los roles `onBegin` y `start` de un conector causal.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bind.ncl'}">bind.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/bind.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;bind&gt;](bind.md) | <u>*rol*</u>, <u>*componente*</u>, *interfaz*, *descriptor* | [&lt;bindParam&gt;](bindparam.md)* | [&lt;link&gt;](link.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *rol* | Cadena | El atributo *role* hace referencia a un rol de conector. |
| *componente* | IDREF. | El atributo *componente* hace referencia a un elemento [&lt;media&gt;](media.md), o a un elemento [&lt;context&gt;](context.md), o a un elemento [&lt;body&gt;](body.md), o a un elemento [&lt;switch&gt;](switch.md).  Estos elementos deben ser elementos secundarios de la misma composición en la que se define el elemento [&lt;link&gt;](link.md), o deben ser la composición en la que se define el elemento [&lt;link&gt;](link.md). |
| *interfaz* | <p>String.</p><p>El valor predeterminado es el ancla de contenido completo.</p> | El atributo *interfaz* se refiere a un [&lt;area&gt;](area.md), [&lt;port&gt;](port.md) o [&lt;switchPort&gt;](switchport.md), del objeto identificado por el atributo *componente*, haciendo referencia a su atributo *id*; o hace referencia a un [&lt;property&gt;](property.md), del objeto identificado por el atributo *componente*, haciendo referencia a su atributo *nombre*. |
| *descriptor* | IDREF. | El atributo *descriptor* hace referencia a un elemento [&lt;descriptor&gt;](descriptor.md). |
