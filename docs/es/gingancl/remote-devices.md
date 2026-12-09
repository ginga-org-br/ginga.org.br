---
title: Dispositivos Remotos
description: Presentaciones multidispositivo sincronizadas en Ginga-NCL que combinan la pantalla principal del televisor con dispositivos complementarios 360 VR y de accesibilidad HTML.
---

# Dispositivos Remotos

Ginga-NCL extiende las aplicaciones de televisión interactiva más allá de la pantalla principal, permitiendo que un único documento declarativo NCL descubra y sincronice dispositivos secundarios como teléfonos inteligentes, visores de accesibilidad y visores de realidad virtual en 360 grados. En la evolución de la capa de codificación de aplicaciones de la TV 3.0 brasileña, el soporte multidispositivo integra clases de dispositivos, eventos entre pantallas y presentaciones complementarias en un modelo declarativo unificado (Moreno et al., 2023; Santos et al., 2024).

## Ejemplos

En el ejemplo a continuación (`multidevice_vlibras_vr360.ncl`), un único documento declarativo NCL coordina un video en bucle en la pantalla principal (`bgVideo`) y una barra de estado en NCLua (`multidevice_guide.lua`) con dos vistas complementarias iniciadas mediante la propiedad `device`: una escena de 360 grados con un punto interactivo (`vr360_companion.ncl360` dirigida a `ncl-360-vr`) y una página HTML con VLibras que recibe actualizaciones sincronizadas de la propiedad `librasGloss` (`vlibras_companion.html` dirigida a `html-accessibility`). Los enlaces causales mantienen sincronizados el conteo de dispositivos conectados (`<deviceClass>.devNumber`) y las interacciones entre pantallas (`onBeginView`, `onEndView` y `onSelection`). Tenga en cuenta que `html-accessibility` es un nombre de clase de dispositivo definido únicamente para este escenario de ejemplo, y no un identificador fijo de la norma: las aplicaciones pueden definir cualquier nombre de clase acordado entre el documento NCL principal y los receptores secundarios.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Dispositivos Remotos en Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',remoteDevicesEmbedded:'ncl-360-vr,html-accessibility',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/multidevice/multidevice_vlibras_vr360.ncl'}">multidevice_vlibras_vr360.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',remoteDevicesEmbedded:'ncl-360-vr,html-accessibility',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/multidevice/multidevice_vlibras_vr360.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

## Referencias

- Joel dos Santos, Rômulo Vieira, Marina Ivanov Josué, Karen Sá Oliveira y Débora Christina Muchaluat Saade. [Multidevice Support in the Next Generation of the Brazilian Terrestrial TV System](https://dl.acm.org/doi/10.1145/3672406.3672412). *Proceedings of the 2024 ACM International Conference on Interactive Media Experiences Workshops* (IMX Workshops '24), 2024.
- Marcelo F. Moreno et al. [R&D Progress on TV 3.0 Application Coding Layer](https://www.set.org.br/ijbe/ed9/artigo1.pdf). *SET International Journal of Broadcast Engineering*, Vol. 9, 2023.
