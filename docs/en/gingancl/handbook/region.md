---
title: "Element &lt;region&gt;"
---

# &lt;region&gt;

The [&lt;region&gt;](region.md) element defines the initial values for the left, right,
top, bottom, height, width, and zIndex properties of a [&lt;media&gt;](media.md) element
that indirectly refers to it by using a [&lt;descriptor&gt;](descriptor.md) element.

The position of a region, as specified by its *top*, *bottom*,
*left*, and *right* attributes, is always relative to the parent
geometry, which is defined by the parent [&lt;region&gt;](region.md) element, or the total
device area in the case of first nesting level regions.

The *top* and *left* attributes are the primary region
positioning attributes.  They place the left-top corner of the region in the
specified distance away from the left-top edge of the parent region (or the
device left-top edge in the case of the outermost region).  Sometimes,
explicitly setting the *bottom* and *right* attributes is
helpful.  Their values state the distance between the region's  right-bottom
corner and the right-bottom corner of the parent region (or the device
right-bottom edge in the case of the outermost region).

<figure class="ginga-diagram-figure">
<svg class="ginga-diagram ginga-diagram--region" viewBox="0 0 460 310" role="img" aria-label="NCL Region Positioning Geometry">
  <defs>
    <marker id="reg-arrow-en" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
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
  <line class="ginga-diagram__dim" x1="176" y1="27" x2="210" y2="27" marker-end="url(#reg-arrow-en)"></line>
  <text class="ginga-diagram__edge-label" x="154" y="32" text-anchor="middle">left</text>
  <line class="ginga-diagram__dim" x1="214" y1="27" x2="238" y2="27" marker-start="url(#reg-arrow-en)"></line>
  <line class="ginga-diagram__dim" x1="300" y1="27" x2="324" y2="27" marker-end="url(#reg-arrow-en)"></line>
  <text class="ginga-diagram__edge-label" x="269" y="32" text-anchor="middle">width</text>
  <line class="ginga-diagram__dim" x1="328" y1="27" x2="356" y2="27" marker-start="url(#reg-arrow-en)"></line>
  <line class="ginga-diagram__dim" x1="406" y1="27" x2="440" y2="27"></line>
  <text class="ginga-diagram__edge-label" x="381" y="32" text-anchor="middle">right</text>
  <line class="ginga-diagram__dim" x1="38" y1="48" x2="62" y2="48"></line>
  <line class="ginga-diagram__dim" x1="38" y1="132" x2="62" y2="132"></line>
  <line class="ginga-diagram__dim" x1="38" y1="214" x2="62" y2="214"></line>
  <line class="ginga-diagram__dim" x1="38" y1="294" x2="62" y2="294"></line>
  <line class="ginga-diagram__dim" x1="50" y1="48" x2="50" y2="74"></line>
  <line class="ginga-diagram__dim" x1="50" y1="104" x2="50" y2="130" marker-end="url(#reg-arrow-en)"></line>
  <text class="ginga-diagram__edge-label" x="50" y="95" text-anchor="middle">top</text>
  <line class="ginga-diagram__dim" x1="50" y1="134" x2="50" y2="156" marker-start="url(#reg-arrow-en)"></line>
  <line class="ginga-diagram__dim" x1="50" y1="188" x2="50" y2="212" marker-end="url(#reg-arrow-en)"></line>
  <text class="ginga-diagram__edge-label" x="50" y="177" text-anchor="middle">height</text>
  <line class="ginga-diagram__dim" x1="50" y1="216" x2="50" y2="238" marker-start="url(#reg-arrow-en)"></line>
  <line class="ginga-diagram__dim" x1="50" y1="268" x2="50" y2="294"></line>
  <text class="ginga-diagram__edge-label" x="50" y="258" text-anchor="middle">bottom</text>
  <text class="ginga-diagram__node-label" x="269" y="178" text-anchor="middle">region</text>
  <text class="ginga-diagram__parent-label" x="269" y="266" text-anchor="middle">parent region</text>
</svg>
</figure>

Child regions cannot stay outside the area established by their parent
regions.

The *zIndex* attribute specifies the region superposition precedence,
where regions with greater *zIndex* values are stacked on top of
regions with smaller *zIndex* values.

### Examples { data-search-exclude }

This example nests a child `<region>` inside a parent `<region>` using relative percentage coordinates.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/region.ncl'}">region.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/region.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;region&gt;](region.md) | <u>*id*</u>, *title*, *left*, *right*, *top*, *bottom*, *height*, *width*, *zIndex* | ([&lt;region&gt;](region.md))* | [&lt;regionBase&gt;](regionbase.md) or [&lt;region&gt;](region.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *id* | It may receive any string value that begins with a letter or an underscore and that only contains letters, digits, `"."`, and `"_"`. | The *id* attribute uniquely identifies the element within a document. |
| *title* | String. | The *title* attribute contains advisory information.  Values of the *title* attribute may be rendered by user agents in a variety of ways. |
| *left* | <p>A real number in the range \[0,100\] ending with the character `"%"` (e.g. "30%"), or a positive integer specifying the attribute value in pixels.  For pixel values, the "px" unit qualifier may be omitted.</p><p>The default value is "0%", if the attribute value cannot be computed from the *width* and *right* attributes.</p> | Left position of the content relative to its parent region (or the device in the case of the outermost region), expressed as a percentage of the parent region *width* dimension (or the device width in the case of the outermost region), or as an absolute value.It places the left position of the region in the specified distance away from the left edge of the parent region (or the device left edge in the case of the outermost region). |
| *right* | <p>A real number in the range \[0,100\] ending with the character `"%"` (e.g. "30%"), or a positive integer specifying the attribute value in pixels.  For pixel values, the "px" unit qualifier may be omitted.</p><p>The default value is "0%", if the attribute value cannot be computed from the *width* and *left* attributes.</p> | Right position of the content relative to its parent region (or the device in the case of the outermost region), expressed as a percentage of the parent region *width* dimension (or the device width in the case of the outermost region), or as an absolute value.It places the right position of the region in the specified distance away from the right edge of the parent region (or the device right edge in the case of the outermost region). |
| *top* | <p>A real number in the range \[0,100\] ending with the character `"%"` (e.g. "30%"), or a positive integer specifying the attribute value in pixels.  For pixel values, the "px" unit qualifier may be omitted.</p><p>The default value is "0%", if the attribute value cannot be computed from the *height* and *bottom* attributes.</p> | Top position of the content relative to its parent region (or the device in the case of the outermost region), expressed as a percentage of the parent region *height* dimension (or the device height in the case of the outermost region), or as an absolute value.It places the top position of the region in the specified distance away from the top edge of the parent region (or the device top edge in the case of the outermost region). |
| *bottom* | <p>A real number in the range \[0,100\] ending with the character `"%"` (e.g. "30%"), or a positive integer specifying the attribute value in pixels.  For pixel values, the "px" unit qualifier may be omitted.</p><p>The default value is "0%", if the attribute value cannot be computed from the *height* and *top* attributes.</p> | Bottom position of the content relative to its parent region (or the device in the case of the outermost region), expressed as a percentage of the parent region *height* dimension (or the device height in the case of the outermost region), or as an absolute value.It places the bottom position of the region in the specified distance away from the bottom edge of the parent region (or the device bottom edge in the case of the outermost region). |
| *height* | <p>A real number in the range \[0,100\] ending with the character `"%"` (e.g. "30%"), or a positive integer specifying the attribute value in pixels.  For pixel values, the "px" unit qualifier may be omitted.</p><p>The default value is "100%" of the parent region *height* dimension (or the device height in the case of the outermost region).</p> | Height of the content to be exhibited, expressed as a percentage of the parent region *height* dimension (or the device height in the case of the outermost region), or as an absolute value. |
| *width* | <p>A real number in the range \[0,100\] ending with the character `"%"` (e.g. "30%"), or a positive integer specifying the attribute value in pixels.  For pixel values, the "px" unit qualifier may be omitted.</p><p>The default value is "100%" of the parent region *width* dimension (or the device width in the case of the outermost region).</p> | Width of the content to be exhibited, expressed as a percentage of the parent region *width* dimension (or the device width in the case of the outermost region), or as an absolute value. |
| *zIndex* | <p>An integer number in the range \[0,255\].</p><p>The default value is 0.</p> | The *zIndex* attribute specifies the superposition precedence, where objects with greater *zIndex* values are stacked on top of objects with smaller *zIndex* values. |
