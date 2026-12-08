---
title: About Ginga-HTML5
description: Overview of Ginga-HTML5 (ABNT NBR 15606-10), the standardized HTML5, CSS, and JavaScript presentation profile for interactive TV 2.5 and TV 3.0 receivers.
---

# Ginga-HTML5

Explore the Ginga-HTML5 examples below:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html">image.html</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html">current_service.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/image.html"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

This Standard (ABNT NBR 15606-10) standardizes a common profile of HTML5, CSS, and JavaScript APIs to be supported by interactive digital television receiver devices. The purpose of this standard is to define a profile that interactive application developers can use, as well as the necessary requirements for implementers of the Ginga middleware. This standard does not specify proprietary extensions to the mentioned technologies, but rather a standardized subset of interest for interactive television (TV 2.5 and TV 3.0).

This Standard is primarily intended for entities that are specifying receivers and/or standards based on Ginga-HTML5. It is also intended for application developers who use the features of Ginga-HTML5 and its APIs. The specification of the HTML5 profile for the Ginga middleware aims to ensure the interoperability of applications across different implementations of platforms that support it.

This Standard does not specify how the Ginga-HTML5 application environment must be implemented in a compliant receiver. A receiver manufacturer can implement its Ginga-HTML5 presentation engine using any implementations, as long as they comply with the specified requirements.

## Architecture and Execution Environment

The Ginga-HTML5 presentation environment operates integrated with the middleware common core (*Ginga Common Core*), sharing tuning resources, graphics planes, main broadcast video, and remote control events.

- **Graphics Plane and Resolution**: HTML5 applications render on a graphics plane supporting alpha compositing (RGBA transparency) overlaid on the broadcast video plane, typically operating at logical resolutions of `1280x720` (HD) or `1920x1080` (Full HD).
- **Application Lifecycle**: Applications are signaled via Application Information Tables (AIT) in the MPEG-2 TS transport stream (or TV 3.0 ROUTE/SLS signaling) or delivered over broadband (hybrid broadcast-broadband), and may launch automatically (*autostart*), on demand, or terminate via broadcaster signaling.
- **Ginga-NCL Integration**: HTML5 applications can run standalone or be embedded as declarative media nodes ([&lt;media&gt;](../gingancl/handbook/media.md)) inside Ginga-NCL documents.

## Supported Technical Profile

| Layer | Supported Specifications |
| :--- | :--- |
| **Markup** | HTML5 (W3C HTML5), including semantic elements, 2D `<canvas>`, `<video>`, `<audio>`, and `<object>` for broadcast video. |
| **Styling** | CSS 2.1, CSS3 Color (opacity/RGBA), CSS3 Backgrounds and Borders, CSS3 2D Transforms, CSS3 Transitions, CSS3 Animations, Flexbox, and Media Queries. |
| **Scripting** | ECMAScript (ES5.1 / ES6+), DOM Level 3 Events, XMLHttpRequest Level 2, Fetch API, Web Storage (`localStorage` / `sessionStorage`), and WebSockets. |
| **Media Formats** | PNG, JPEG, GIF, and SVG images; AAC-LC and MP3 audio; H.264/AVC video (MP4 and MPEG-DASH) alongside the tuned broadcast channel elementary stream. |
| **Fonts** | Support for `@font-face` (TrueType/OpenType and WOFF) in addition to the receiver's default *Tiresias* / sans-serif font family. |

## Ginga-CC WebServices Integration

HTML5 applications running on Ginga interact with broadcast resources, receiver settings, media players, and companion devices through **Ginga-CC-WebServices** (ABNT NBR 15606-11), which standardizes the Common Core REST and WebSocket APIs exposed to interactive TV applications.
