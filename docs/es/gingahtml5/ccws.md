---
title: Integración con Ginga-CC WebServices
description: Cómo las aplicaciones Ginga-HTML5 se integran con las APIs REST y WebSocket de Ginga-CC-WebServices (ABNT NBR 15606-11), incluido el ejemplo interactivo current_service.html.
---

# Integración con Ginga-CC WebServices

Explore el ejemplo de Ginga-CC WebServices a continuación:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html'}">current_service.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Las aplicaciones HTML5 ejecutadas en Ginga interactúan con los recursos de radiodifusión, ajustes del receptor, reproductores multimedia y dispositivos secundarios mediante **Ginga-CC-WebServices** (ABNT NBR 15606-11), que estandariza las APIs REST y WebSocket expuestas por el núcleo común de Ginga.

## Ejemplo: Consultando el Servicio Actual

El ejemplo interactivo `current_service.html` anterior demuestra cómo una aplicación HTML5 consulta el endpoint de Ginga Common Core WebServices para inspeccionar los metadatos del servicio de radiodifusión sintonizado actualmente.
