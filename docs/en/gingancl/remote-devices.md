---
title: Remote Devices
description: Synchronized multidevice presentations in Ginga-NCL combining a main TV screen with companion 360 VR and HTML accessibility devices.
---

# Remote Devices

Ginga-NCL extends interactive TV applications beyond the primary screen, allowing a single declarative NCL document to discover and synchronize companion devices such as smartphones, accessibility viewers, and 360-degree headsets. In the evolution of the Brazilian TV 3.0 application coding layer, multidevice support integrates device classes, cross-device events, and companion presentations into a unified declarative model (Moreno et al., 2023; Santos et al., 2024).

## Examples

In the example below (`multidevice_vlibras_vr360.ncl`), a single declarative NCL document coordinates a looping main-screen video (`bgVideo`) and an NCLua status bar (`multidevice_guide.lua`) with two companion views launched through the `device` property: a 360-degree scene with an interactive hotspot (`vr360_companion.ncl360` targeting `ncl-360-vr`) and a VLibras HTML sign-language view receiving synchronized `librasGloss` updates (`vlibras_companion.html` targeting `html-accessibility`). Causal links keep device counts (`<deviceClass>.devNumber`) and cross-device interactions (`onBeginView`, `onEndView`, and `onSelection`) synchronized across screens. Note that `html-accessibility` is a custom device class name chosen specifically for this scenario rather than a fixed standard identifier: applications can define any class name agreed upon between the main NCL document and companion receivers.

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Remote Devices Ginga Playground examples">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',remoteDevicesEmbedded:'ncl-360-vr,html-accessibility',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/multidevice/multidevice_vlibras_vr360.ncl'}">multidevice_vlibras_vr360.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',remoteDevicesEmbedded:'ncl-360-vr,html-accessibility',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/multidevice/multidevice_vlibras_vr360.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

## References

- Joel dos Santos, Rômulo Vieira, Marina Ivanov Josué, Karen Sá Oliveira, and Débora Christina Muchaluat Saade. [Multidevice Support in the Next Generation of the Brazilian Terrestrial TV System](https://dl.acm.org/doi/10.1145/3672406.3672412). *Proceedings of the 2024 ACM International Conference on Interactive Media Experiences Workshops* (IMX Workshops '24), 2024.
- Marcelo F. Moreno et al. [R&D Progress on TV 3.0 Application Coding Layer](https://www.set.org.br/ijbe/ed9/artigo1.pdf). *SET International Journal of Broadcast Engineering*, Vol. 9, 2023.
