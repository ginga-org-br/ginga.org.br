---
title: "Element &lt;causalConnector&gt;"
---

# &lt;causalConnector&gt;

The [&lt;causalConnector&gt;](causalconnector.md) element represents a causal relation that may be
used for creating relationships ([&lt;link&gt;](link.md) elements) in NCL documents.  In
a causal relation, a condition must be satisfied in order to trigger an
action.

A [&lt;causalConnector&gt;](causalconnector.md) specifies a relation independently of
relationships, that is, it does not specify which nodes (represented by
[&lt;media&gt;](media.md), [&lt;context&gt;](context.md), [&lt;body&gt;](body.md), and [&lt;switch&gt;](switch.md) elements) will
interact through the relation.  A [&lt;link&gt;](link.md) element, in its turn,
represents a relationship of the type defined by its referred connector,
interconnecting different nodes.  Links representing the same type of
relation, but interconnecting different nodes, may reuse the same connector,
reusing all its previous specification.

A [&lt;causalConnector&gt;](causalconnector.md) defines, through its child elements, a set of
interface points, called roles.  A [&lt;link&gt;](link.md) element refers to a
[&lt;causalConnector&gt;](causalconnector.md) and defines a set of binds ([&lt;bind&gt;](bind.md) child
elements of the [&lt;link&gt;](link.md) element), which associate each link endpoint
(node interface) to a role of the referred connector.

Relations in NCL are based on events.  An NCL event is an occurrence in time
that may be instantaneous or have a measurable duration.  Each event defines
a state machine that is maintained by the NCL player (see Figure 1).
Moreover, every event has an associated attribute, named
*occurrences*, which counts how many times the event transits from
occurring to sleeping state during a document presentation.  Events of
presentation and attribution types have also an attribute named
*repetitions*, which counts how many times the event shall be
automatically restarted (transited from sleeping to occurring states) by the
NCL player.  This attribute may contain the "indefinite" value, leading to
an endless loop of the event occurrences until some external interruption.

<figure class="ginga-diagram-figure">
<svg class="ginga-diagram ginga-diagram--state-machine" viewBox="0 0 560 270" role="img" aria-label="NCL Event State Machine">
  <defs>
    <marker id="sm-arrow-en" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor"></path>
    </marker>
  </defs>
  <ellipse class="ginga-diagram__node" cx="280" cy="42" rx="76" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="280" y="47" text-anchor="middle">paused</text>
  <ellipse class="ginga-diagram__node" cx="96" cy="210" rx="78" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="96" y="215" text-anchor="middle">sleeping</text>
  <ellipse class="ginga-diagram__node" cx="464" cy="210" rx="78" ry="26"></ellipse>
  <text class="ginga-diagram__node-label" x="464" y="215" text-anchor="middle">occurring</text>
  <path class="ginga-diagram__edge" d="M 152 190 Q 280 128 408 190" marker-end="url(#sm-arrow-en)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="150" text-anchor="middle">start</text>
  <path class="ginga-diagram__edge" d="M 386 210 L 176 210" marker-end="url(#sm-arrow-en)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="202" text-anchor="middle">stop | natural end</text>
  <path class="ginga-diagram__edge" d="M 408 230 Q 280 268 152 230" marker-end="url(#sm-arrow-en)"></path>
  <text class="ginga-diagram__edge-label" x="280" y="262" text-anchor="middle">abort</text>
  <path class="ginga-diagram__edge" d="M 436 184 L 324 66" marker-end="url(#sm-arrow-en)"></path>
  <text class="ginga-diagram__edge-label" x="348" y="128" text-anchor="end">pause</text>
  <path class="ginga-diagram__edge" d="M 342 56 L 454 176" marker-end="url(#sm-arrow-en)"></path>
  <text class="ginga-diagram__edge-label" x="414" y="114" text-anchor="start">resume</text>
  <path class="ginga-diagram__edge" d="M 224 58 L 110 180" marker-end="url(#sm-arrow-en)"></path>
  <text class="ginga-diagram__edge-label" x="150" y="108" text-anchor="end">stop | abort</text>
</svg>
<figcaption>Figure 1: NCL event state machine.</figcaption>
</figure>

NCL 3.0 EDTV profile defines the following types of events:

- presentation event: defined by the presentation of a subset of
    information units of a media object content.  Presentation events are
    specified in NCL on [&lt;area&gt;](area.md) elements, or on media nodes themselves
    (on their whole content anchors).  Presentation events may also be
    defined on composite nodes (represented by [&lt;body&gt;](body.md), [&lt;context&gt;](context.md),
    or [&lt;switch&gt;](switch.md) elements), representing the presentation of information
    units of any node inside the composite node);

- selection event: defined by the selection of a subset of information
    units of a media object content being presented.  Selection events are
    specified in NCL on [&lt;area&gt;](area.md) elements, or on media nodes themselves
    (on their whole content anchors);

- attribution event: defined by the attribution of a value to a property
    of a node (represented by a [&lt;media&gt;](media.md), [&lt;body&gt;](body.md), or [&lt;context&gt;](context.md)
    element), which must be declared in a [&lt;property&gt;](property.md) child element of
    the node; and

- composition event: defined by the presentation of the structure of a
    composite node (represented by a [&lt;body&gt;](body.md), [&lt;context&gt;](context.md), or
    [&lt;switch&gt;](switch.md) element).  Composition events are used to present the
    composite map (composite organization).  This functionality is optional
    in EDTV/BDTV profiles.

### Examples { data-search-exclude }

This example declares an `onBeginStart` `<causalConnector>` that starts one media object when another begins.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/causalConnector.ncl'}">causalConnector.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/causalConnector.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;causalConnector&gt;](causalconnector.md) | <u>*id*</u> | ([&lt;connectorParam&gt;](connectorparam.md)*, ([&lt;simpleCondition&gt;](simplecondition.md) &#124; [&lt;compoundCondition&gt;](compoundcondition.md)), ([&lt;simpleAction&gt;](simpleaction.md) &#124; [&lt;compoundAction&gt;](compoundaction.md))) | [&lt;connectorBase&gt;](connectorbase.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *id* | It may receive any string value that begins with a letter or an underscore and that only contains letters, digits, `"."`, and `"_"`. | The *id* attribute uniquely identifies the element within a document. |
