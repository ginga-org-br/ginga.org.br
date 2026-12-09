---
title: Dispositivos Remotos
description: Apresentações multidispositivos sincronizadas em Ginga-NCL combinando a tela principal da TV com dispositivos secundários 360 VR e de acessibilidade HTML.
---

# Dispositivos Remotos

O Ginga-NCL estende aplicações de TV interativa para além da tela principal, permitindo que um único documento declarativo NCL descubra e sincronize dispositivos secundários, como smartphones, visualizadores de acessibilidade e óculos de realidade virtual em 360 graus. Na evolução da camada de codificação de aplicações da TV 3.0 brasileira, o suporte a multidispositivos integra classes de dispositivos, eventos entre telas e apresentações complementares em um modelo declarativo unificado (Moreno et al., 2023; Santos et al., 2024).

## Exemplos

No exemplo abaixo (`multidevice_vlibras_vr360.ncl`), um único documento declarativo NCL coordena um vídeo em repetição na tela principal (`bgVideo`) e uma barra de status em NCLua (`multidevice_guide.lua`) com duas visões secundárias iniciadas por meio da propriedade `device`: uma cena em 360 graus com ponto de interesse interativo (`vr360_companion.ncl360` direcionada a `ncl-360-vr`) e uma página HTML com VLibras que recebe atualizações sincronizadas da propriedade `librasGloss` (`vlibras_companion.html` direcionada a `html-accessibility`). Elos causais mantêm a contagem de dispositivos conectados (`<deviceClass>.devNumber`) e interações entre telas (`onBeginView`, `onEndView` e `onSelection`) sincronizadas. Observe que `html-accessibility` é um nome de classe de dispositivo definido apenas para este cenário de exemplo, e não um identificador fixo da norma: as aplicações podem escolher qualquer nome de classe acordado entre o documento NCL principal e os receptores secundários.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos de Dispositivos Remotos no Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',remoteDevicesEmbedded:'ncl-360-vr,html-accessibility',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/multidevice/multidevice_vlibras_vr360.ncl'}">multidevice_vlibras_vr360.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',remoteDevicesEmbedded:'ncl-360-vr,html-accessibility',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/multidevice/multidevice_vlibras_vr360.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

## Artigos de Referência

- Joel dos Santos, Rômulo Vieira, Marina Ivanov Josué, Karen Sá Oliveira e Débora Christina Muchaluat Saade. [Multidevice Support in the Next Generation of the Brazilian Terrestrial TV System](https://dl.acm.org/doi/10.1145/3672406.3672412). *Proceedings of the 2024 ACM International Conference on Interactive Media Experiences Workshops* (IMX Workshops '24), 2024.
- Marcelo F. Moreno et al. [R&D Progress on TV 3.0 Application Coding Layer](https://www.set.org.br/ijbe/ed9/artigo1.pdf). *SET International Journal of Broadcast Engineering*, Vol. 9, 2023.
