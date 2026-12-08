---
title: Sobre Ginga-NCL
description: Descripción general de Ginga-NCL, entorno de presentación declarativa en Nested Context Language (NCL) para TV Digital ISDB-Tb y TV 3.0, incluidas las versiones 3.0 a 4.0 e informes de la PUC-Rio.
---

# Ginga-NCL

Explore los ejemplos de Ginga-NCL a continuación:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_image.ncl">media_image.ncl</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_video.ncl">media_video.ncl</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_nclua.ncl">media_nclua.ncl</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_ncl.ncl">media_ncl.ncl</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_html.ncl">media_html.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="https://ginga.org.br/gingaf/playground/?app=https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_image.ncl"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

Ginga-NCL es el subsistema Ginga encargado de la presentación de documentos NCL y fue desarrollado en la PUC-Rio (Pontificia Universidad Católica de Río de Janeiro). Define un entorno de presentación para aplicaciones declarativas escritas en NCL. NCL es un lenguaje de aplicación XML que proporciona soporte para especificar la sincronización espacio-temporal entre objetos de medios, contenido de medios y alternativas de presentación, exhibición en múltiples dispositivos y producción en vivo de programas interactivos no lineales.

## ¿Qué es NCL?

NCL es el acrónimo de *Nested Context Language*.

NCL es un lenguaje declarativo (una aplicación XML) especificado de forma modular, con el objetivo de combinar sus módulos en perfiles de lenguaje.

Entre los perfiles de NCL se encuentran aquellos dirigidos al dominio DTV. La flexibilidad de NCL, su facilidad de reutilización, el soporte multidispositivo, la adaptabilidad del contenido y de la presentación y, principalmente, su soporte intrínseco para definir la sincronización espacio-temporal entre objetos de medios (incluidos los provenientes de las interacciones del espectador) hacen de NCL una solución excepcional para todo tipo de sistemas de TV Digital interactiva.

NCL es el lenguaje declarativo del middleware DTV japonés-brasileño ISDB-T<sub>B</sub>[^1][^2], y también la Recomendación UIT-T para servicios de IPTV[^3].

NCL mantiene una separación estricta entre el contenido y la estructura de la aplicación. NCL no define ningún contenido multimedia por sí mismo: en cambio, define el pegamento que mantiene unidos los medios en presentaciones multimedia. Así, un documento NCL solo define cómo se estructuran y relacionan los objetos multimedia en el tiempo y el espacio.

Como lenguaje *pegamento*, NCL no restringe ni prescribe ningún tipo de contenido de objeto multimedia. Los objetos multimedia admitidos dependen de los reproductores multimedia integrados en el formateador NCL (el reproductor NCL).

Por lo tanto, podemos tener contenido perceptual, como videos, imágenes, audios y textos, como objetos multimedia NCL. También podemos tener objetos multimedia con código imperativo, como Lua, ECMAScript o Java. Además, podemos tener objetos multimedia con código declarativo, como HTML, SVG, X3D, SMIL y la propia NCL (las aplicaciones NCL pueden incorporar otras aplicaciones NCL). De este modo, NCL no sustituye a otros lenguajes, sino que los integra, relacionando todos los objetos en el tiempo y el espacio en una presentación distribuida en múltiples dispositivos.

## Versiones NCL

Las siguientes instrucciones de procesamiento deben escribirse en un documento NCL. Identifican las aplicaciones NCL y la versión de NCL con la que cumple el documento.

```xml
<?xml version="1.0" encoding="ISO-8859-1"?>
<ncl id="any string" xmlns="http://www.ncl.org.br/NCL3.0/EDTVProfile">
```

Una versión específica se indica en la ruta URI, donde el número de versión `x.y` se escribe inmediatamente después de `/NCL`.

El número de versión de una especificación de documento NCL consta de un número principal (*major*) y un número secundario (*minor*), separados por un punto. Los números se representan como cadenas decimales sin ceros a la izquierda. El número de versión estándar inicial es `3.0`.

Las nuevas versiones de NCL se publican de acuerdo con la siguiente política de versionado: si los reproductores NCL compatibles con versiones anteriores aún pueden procesar un documento basado en la especificación revisada (debido a correcciones de errores, razones operativas o la adición de una notación concisa o "azúcar sintáctico" traducible en tiempo de compilación a la anterior), la nueva versión actualiza el número secundario. Si los reproductores anteriores no pueden procesar documentos basados en la nueva especificación, debe actualizarse el número principal.

| Versión | Referencia Normativa | URI de Namespace Estándar | Aspectos Destacados |
| :--- | :--- | :--- | :--- |
| **NCL 3.0** | ABNT NBR 15606-2 (2007 / 2011), UIT-T H.761 | `http://www.ncl.org.br/NCL3.0/EDTVProfile` | Lenguaje declarativo base de ISDB-Tb (perfiles EDTV/BDTV), sincronización espacio-temporal, conectores causales, reglas adaptativas, comandos de edición en vivo y scripts NCLua. |
| **NCL 3.1** | ABNT NBR 15606-2 (2018 / 2020) | `http://www.ncl.org.br/NCL3.1/EDTVProfile` | Extensiones retrocompatibles para Ginga Perfil D / TV 2.5, propiedades multimedia mejoradas, incrustación de objetos HTML5 e integración directa con Ginga-CC-WebServices. |
| **NCL 4.0** | ABNT NBR 15606-2:2023 | `http://www.ncl.org.br/NCL4.0/EDTVProfile` | Especificación modernizada que alinea la sincronización multimedia declarativa con receptores de TV 2.5 y TV 3.0, perfiles de medios y dispositivos actualizados, mejoras multidispositivo e interoperabilidad ampliada con NCLua y WebServices. |

## Referencia del Manual NCL

Las páginas de referencia de elementos NCL en esta sección (comenzando por [&lt;media&gt;](handbook/media.md)) adaptan el manual rápido *NCL Handbook* de Luiz Fernando Gomes Soares y Guilherme F. Lima (Departamento de Informática, PUC-Rio, Nº 18/13, ISSN 0103-9741), acompañadas de ejemplos interactivos en Ginga Playground.

## Informes de la PUC-Rio

- Luiz Fernando Gomes Soares.  
    **[Introduction to DTV and to Ginga-NCL](/assets/pdf/Introduction%20to%20DTV%20and%20to%20Ginga-NCL.pdf)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio.

- Luiz Fernando Gomes Soares.  
    **[Part 11 – Declarative Hypermedia Objects in NCL: Nesting Objects with NCL Code in NCL Documents](/assets/pdf/Part%2011%20-%20NCL3.0-DO.pdf)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2009.

- Luiz Fernando Gomes Soares.  
    **[Part 12 – Support to Multiple Exhibition Devices](/assets/pdf/Part%2012%20-%20NCL3.0-MD.pdf)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2009.

- Luiz Fernando Gomes Soares.  
    **[Part 13 - Ginga-NCL Implementors Guide v1.0](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2009.

- Luiz Fernando Gomes Soares, Francisco Sant'Anna, Renato Cerqueira.  
    **[Part 10 – Imperative Objects in NCL: The NCLua Scripting Language](/assets/pdf/Part%2010%20-%20NCL3.0-IO.pdf)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2008.

- Luiz Fernando Gomes Soares, Rogério Ferreira Rodrigues.  
    **[Part 8 – NCL (Nested Context Language) Digital TV Profiles](/assets/pdf/Part%208%20-%20NCL3.0-DTV_0.pdf)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2006.

- Luiz Fernando Gomes Soares, Rogério Ferreira Rodrigues, Romualdo Monteiro Resende Costa, Marcio Ferreira Moreno.  
    **[Part 9 – NCL Live Editing Commands](/assets/pdf/Part%209%20-%20NCL3.0-EC.pdf)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2006.

- Luiz Fernando Gomes Soares, Rogério Ferreira Rodrigues.  
    **[Nested Context Model 3.0. Part 1 – NCM Core](/assets/pdf/Part1%20-%20NCM%203.0.pdf)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2005.

- M.T. Medina, C.C. Ribeiro, Luiz Fernando Gomes Soares.  
    **[Automatic Scheduling of Hypermedia Documents with Elastic Times](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2001.

- Rogério Ferreira Rodrigues, Bruno Bachelet, Philippe Mahey, Luiz Fernando Gomes Soares.  
    **[Elastic Time Computations for Hypermedia Documents](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2001.

- Débora Christina Muchaluat Saade, Sérgio Colcher, Luiz Fernando Gomes Soares.  
    **[Relações de Sincronização Espaço-Temporal Hipermídia Também Merecem Status de Primeira Classe](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2001.

- M.F. Felix, Edward Hermann Haeusler, Luiz Fernando Gomes Soares.  
    **[Validating Hypermedia Documents: a Timed Automata Approach](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografías en Ciencia de la Computación, Departamento de Informática, PUC-Rio, 2001.

[^1]: Associação Brasileira de Normas Técnicas.  NBR 15606-2.  Televisión digital terrestre -- Especificación de codificación y transmisión de datos para radiodifusión digital -- Parte 2: Ginga-NCL para receptores fijos y móviles -- Lenguaje de aplicación XML para codificación de aplicaciones. Segunda edición. Mayo de 2011. Disponible en https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/espanol/
[^2]: Associação Brasileira de Normas Técnicas. NBR 15606-5.  Televisión digital terrestre -- Codificación de datos y especificaciones de transmisión para radiodifusión digital -- Parte 5: Ginga-NCL para receptores portátiles -- Lenguaje XML de aplicación para codificación de aplicaciones. Segunda edición. Mayo de 2011. Disponible en https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/espanol/
[^3]: Recomendación UIT-T H.761. Nested Context Language (NCL) y Ginga-NCL para Servicios IPTV. Ginebra, abril de 2009. Disponible en http://www.itu.int/rec/T-REC-H.761
