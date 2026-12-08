---
title: Ginga-CC WebServices Integration
description: How Ginga-HTML5 applications integrate with Ginga-CC-WebServices (ABNT NBR 15606-11) REST and WebSocket APIs, including the interactive current_service.html example.
---

# Ginga-CC WebServices Integration

Explore the Ginga-CC WebServices example below:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html'}">current_service.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

HTML5 applications running on Ginga interact with broadcast resources, receiver settings, media players, and companion devices through **Ginga-CC-WebServices** (ABNT NBR 15606-11), which standardizes the Common Core REST and WebSocket APIs exposed to interactive TV applications.

## Example: Querying the Current Service

The interactive `current_service.html` example above demonstrates how an HTML5 application queries the Ginga Common Core WebServices endpoint to inspect metadata about the currently tuned broadcast service.
