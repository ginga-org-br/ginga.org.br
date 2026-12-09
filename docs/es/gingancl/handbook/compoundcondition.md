---
title: "Elemento &lt;compoundCondition&gt;"
---

# &lt;compoundCondition&gt;

El elemento [&lt;compoundCondition&gt;](compoundcondition.md) define una expresión lógica entre sus
elementos secundarios mediante su atributo booleano *operador*.

También se puede definir un atributo *delay* especificando que el compuesto
la condición es verdadera después de un retraso de tiempo desde la expresión que relaciona a su hijo
elementos es cierto.

Cuando una condición compuesta "y" relaciona más de una condición desencadenante
(es decir, una condición que se cumple en un tiempo infinitesimal
instante –--como por ejemplo, el final de la presentación de un objeto), el compuesto
condición se considerará verdadera en el instante inmediato posterior a todas las
se cumplen las condiciones de activación.

### Ejemplos { data-search-exclude }

Este ejemplo combina condiciones con el operador `or` dentro de `<compoundCondition>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/compoundCondition.ncl'}">compoundCondition.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/compoundCondition.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Sintaxis { data-search-exclude }

| Elemento | Atributos | Contenido | Padre |
| --- | --- | --- | --- |
| [&lt;compoundCondition&gt;](compoundcondition.md) | <u>*operador*</u>, *retraso* | (([&lt;simpleCondition&gt;](simplecondition.md) &#124; [&lt;compoundCondition&gt;](compoundcondition.md))+,([&lt;assessmentStatement&gt;](assessmentstatement.md) &#124; [&lt;compoundStatement&gt;](compoundstatement.md))*) | [&lt;causalConnector&gt;](causalconnector.md) o [&lt;compoundCondition&gt;](compoundcondition.md) |

### Atributos { data-search-exclude }

| Nombre | Valor | Descripción |
| --- | --- | --- |
| *operador* | "y" o "o". | El atributo *operador* define una expresión lógica entre los [&lt;compoundCondition&gt;](compoundcondition.md) elementos secundarios. |
| *retraso* | <p>El atributo *retraso* se especificará de acuerdo con uno de los siguientes sintaxis:</p><ol><li>"Horas:Minutos:Segundos.Fracción", donde "Horas" es un número entero en el intervalo \[0,23\], "Minutos" es un número entero en el intervalo \[0,59\], "Segundos" es un número entero en el intervalo 0,59 y "Fracción" es un intervalo positivo entero,</li><li>Seconds"s", donde "Segundos" es un real positivo número.</li></ol><p>El valor predeterminado es "0s".</p> | El atributo *delay* define que [&lt;compoundCondition&gt;](compoundcondition.md) es verdadero después de un retraso de tiempo desde que la expresión que relaciona sus elementos secundarios es verdadera. |
