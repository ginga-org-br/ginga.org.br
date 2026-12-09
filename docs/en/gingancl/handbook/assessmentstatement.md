---
title: "Element &lt;assessmentStatement&gt;"
---

# &lt;assessmentStatement&gt;

The [&lt;assessmentStatement&gt;](assessmentstatement.md) element is used to compare variable values
specified in [&lt;attributeAssessment&gt;](attributeassessment.md) elements, or to compare the values
of these variables with absolute values specified in [&lt;valueAssessment&gt;](valueassessment.md)
elements.

The [&lt;assessmentStatement&gt;](assessmentstatement.md) element has a *comparator* attribute
that compares the values inferred from its child elements
([&lt;attributeAssessment&gt;](attributeassessment.md) elements and [&lt;valueAssessment&gt;](valueassessment.md) elements).

### Examples { data-search-exclude }

This example uses `<assessmentStatement>` inside a connector to check a property before triggering an action.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/assessmentStatement.ncl'}">assessmentStatement.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/assessmentStatement.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;assessmentStatement&gt;](assessmentstatement.md) | <u>*comparator*</u> | ([&lt;attributeAssessment&gt;](attributeassessment.md), ([&lt;attributeAssessment&gt;](attributeassessment.md) &#124; [&lt;valueAssessment&gt;](valueassessment.md))) | [&lt;compoundCondition&gt;](compoundcondition.md) or [&lt;compoundStatement&gt;](compoundstatement.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *comparator* | "eq", "ne", "gt", "lt", "gte", or "lte". | The *comparator* attribute compares the values inferred from the child elements of the [&lt;assessmentStatement&gt;](assessmentstatement.md) element. |
