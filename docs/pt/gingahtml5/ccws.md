---
title: Integração com Ginga-CC WebServices
description: Como aplicações Ginga-HTML5 integram-se às APIs REST e WebSocket do Ginga-CC-WebServices (ABNT NBR 15606-11), incluindo o exemplo interativo current_service.html.
---

# Integração com Ginga-CC WebServices

Explore o exemplo de Ginga-CC WebServices abaixo:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html'}">current_service.html</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/current_service.html'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Aplicações HTML5 executadas no Ginga interagem com recursos de radiodifusão, configurações do receptor, reprodutores de mídia e dispositivos secundários por meio do **Ginga-CC-WebServices** (ABNT NBR 15606-11), que padroniza as APIs REST e WebSocket expostas pelo Ginga Common Core.

## Exemplo: Consultando o Serviço Atual

O exemplo interativo `current_service.html` acima demonstra como uma aplicação HTML5 consulta o endpoint do Ginga Common Core WebServices para obter os metadados do serviço de radiodifusão sintonizado no momento.
