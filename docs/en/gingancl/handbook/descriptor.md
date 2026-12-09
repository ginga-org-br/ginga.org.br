---
title: "Element &lt;descriptor&gt;"
---

# &lt;descriptor&gt;

The [&lt;descriptor&gt;](descriptor.md) element defines the initial values for properties of
[&lt;media&gt;](media.md) elements.  These initial values are defined in attributes of
the element, or in child [&lt;descriptorParam&gt;](descriptorparam.md) elements.

### Examples { data-search-exclude }

This example links a `<media>` element to a screen `<region>` through a `<descriptor>`.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/descriptor.ncl'}">descriptor.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/descriptor.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

### Syntax { data-search-exclude }

| Element | Attributes | Content | Parent |
| --- | --- | --- | --- |
| [&lt;descriptor&gt;](descriptor.md) | <u>*id*</u>, *player*, *explicitDur*, *region*, *freeze*, *moveLeft*, *moveRight*, *moveUp*, *moveDown*, *focusIndex*, *focusBorderColor*, *focusBorderWidth*, *focusBorderTransparency*, *focusSrc*, *focusSelSrc*, *selBorderColor*, *transIn*, *transOut* | ([&lt;descriptorParam&gt;](descriptorparam.md))* | [&lt;descriptorBase&gt;](descriptorbase.md) |

### Attributes { data-search-exclude }

| Name | Value | Description |
| --- | --- | --- |
| *id* | It may receive any string value that begins with a letter or an underscore and that only contains letters, digits, "." and "_". | The *id* attribute uniquely identifies the element within a document. |
| *player* | String.  If not specified, the player is determined by the object type, defined by the type attribute of the [&lt;media&gt;](media.md) element, or is inferred by the file extension used in the *src* attribute of the [&lt;media&gt;](media.md) element. | Identifies the presentation tool to be used. |
| *explicitDur* | <p>The *explicitDur* attribute is specified according with one of the following syntax:</p><ol><li>"Hours:Minutes:Seconds.Fraction", where "Hours" is an integer in the \[0,23\] interval, "Minutes" is an integer in the \[0,59\] interval, "Seconds" is an integer in the \[0,59\] interval, and "Fraction" is a positive integer,</li><li>Seconds"s", where "Seconds" is a positive real number.</li></ol><p>For continuous media, the default value shall be set to the natural duration, otherwise it must be set to nil.</p> | Gives the duration of an object. |
| *region* | IDREF. | The *region* attribute identifies a [&lt;region&gt;](region.md) element used to initialize the left, right, top, bottom, height, width, and zIndex properties of the [&lt;media&gt;](media.md) element that refers to the [&lt;descriptor&gt;](descriptor.md) element. |
| *freeze* | <p>"true" or "false".</p><p>The default value is "false".</p> | The *freeze* attribute defines what will happen with an object at the end of its presentation, if the end content is frozen ("true") or not ("false"). |
| *moveLeft* | Positive integer. | The *moveLeft* attribute specifies a value equal to the *focusIndex* value associated to an element to which the focus should be applied when the "left-arrow" key is pressed. |
| *moveRight* | Positive integer. | The *moveRight* attribute specifies a value equal to the *focusIndex* value associated to an element to which the focus should be applied when the "right-arrow" key is pressed. |
| *moveUp* | Positive integer. | The *moveUp* attribute specifies a value equal to the *focusIndex* value associated to an element to which the focus should be applied when the "up-arrow" key is pressed. |
| *moveDown* | Positive integer. | The *moveDown* attribute specifies a value equal to the *focusIndex* value associated to an element to which the focus should be applied when the "down-arrow" key is pressed. |
| *focusIndex* | Positive integer | The *focusIndex* attribute specifies an index for the [&lt;media&gt;](media.md) element to which the focus may be applied.  When the corresponding property is not defined, the object is considered as if no focus could be set. |
| *focusBorderColor* | <p>"white", "black", "silver", "gray", "red", "maroon", "fuchsia", "purple", "lime", "green", "yellow", "olive", "blue", "navy", "aqua", or "teal".</p><p>The default value is given by the "default.focusBorderColor" property of the *settings* object.</p> | Defines the color to decorate the screen region where the object on focus is being presented, before it is selected. |
| *focusBorderWidth* | <p>Integer.</p><p>The default value is defined by the "default.focusBorderWidth" property of the *settings* object.</p> | Width, in pixels, applied to the border of an element in focus. |
| *focusBorderTransparency* | <p>A real number in the \[0,1\] interval, or a real number in the \[0,100\] interval ending with the character "%" (e.g. "30%").</p><p>The default value is defined by the "default.focusTransparency" property of the *settings* object.</p> | Transparency applied to the border of an element in focus, with 1 or 100% meaning full transparency and 0 or 0% meaning no transparency. |
| *focusSrc* | <p>The following are valid values:</p><ul><li><code>file:///file_path/#fragment_identifier</code> -- for local files,</li><li><code>http://server_identifier/file_path/#fragment_identifier</code> -- for remote files downloaded using the HTTP protocol,</li><li><code>https://server_identifier/file_path/#fragment_identifier</code> -- for remote files downloaded using the HTTPS protocol,</li><li><code>rtsp://server_identifier/file_path/#fragment_identifier</code> -- for streams downloaded using the RTSP protocol,</li><li><code>rtp://server_identifier/file_path/#fragment_identifier</code> -- for streams downloaded using the RTP protocol,</li><li><code>ncl-mirror://media_element_identifier</code> -- for a content flow identical to the one in presentation by another [&lt;media&gt;](media.md) element,</li><li><code>sbtvd-ts:</code> or <code>isdb-ts:</code> or <code>ts://program_number.component_tag</code> -- for elementary streams received from the transport stream.</li></ul><p>For *src* attribute whose value identifies the "sbtvd-ts", "isdb-ts", or "ts" scheme, the "program_number.component_tag", can be substituted by the following reserved words:</p><ul><li>"video" -- corresponding to the primary video ES being presented on the video plan,</li><li>"audio" -- corresponding to the primary audio ES,</li><li>"text" -- corresponding to the primary text ES,</li><li>"video(i)" -- corresponding to the *i*-th smaller video ES "component_tag" listed in the PMT of the tuned services,</li><li>"audio(i)" -- corresponding to the *i*-th smaller audio ES "component_tag" listed in the PMT of the tuned services, or</li><li>"text(i)" -- corresponding to the *i*-th smaller text ES "component_tag" listed in the PMT of the tuned services.</li></ul> | The *focusSrc* attribute can specify an alternative media source to be presented, instead of the current presentation, if an element receives the focus.  This attribute follows the same rules of the *src* attribute of the [&lt;media&gt;](media.md) element. |
| *focusSelSrc* | Same as for *focusSrc*. | When an element on focus is selected, by pressing the activation ("SELECT" or "ENTER") key, the *focusSelSrc* property can specify an alternative media source to be presented, instead of the current presentation.  This attribute follows the same rules of the *src* attribute of the [&lt;media&gt;](media.md) element. |
| *selBorderColor* | <p>"white", "black", "silver", "gray", "red", "maroon", "fuchsia", "purple", "lime", "green", "yellow", "olive", "blue", "navy", "aqua", or "teal".</p><p>The default value is given by the "default.selBorderColor" property of the *settings* object.</p> | Defines the color to decorate the screen region where the object on focus is being presented, after it is selected. |
| *transIn* | Semicolon-separated list of IDREFs. | The *transIn* attribute is a semicolon-separated list of [&lt;transition&gt;](transition.md) element identifiers. |
| *transOut* | Semicolon-separated list of IDREFs. | The *transOut* attribute is a semicolon-separated list of [&lt;transition&gt;](transition.md) element identifiers. |
