---
title: About Ginga-NCL
description: Overview of Ginga-NCL, the declarative Nested Context Language (NCL) presentation environment for ISDB-Tb and TV 3.0 digital television, including versions 3.0 to 4.0 and PUC-Rio reports.
---

# Ginga-NCL

Explore the Ginga-NCL examples below:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ginga Playground examples">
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

Ginga-NCL is the Ginga subsystem in charge of the presentation of NCL documents and was developed at PUC-Rio (Pontifical Catholic University of Rio de Janeiro). It defines a presentation environment for declarative applications written in NCL. NCL is an XML application language that provides support for specifying spatio-temporal synchronization among media objects, media content and presentation alternatives, exhibition on multiple devices, and live producing of interactive non-linear programs

## What is NCL?

NCL is the acronym for *Nested Context Language*.

NCL is a declarative language, indeed an XML application, which has been
specified in a modular way, aiming at combining its modules into language
profiles.

Among the NCL profiles are those targeting DTV domain.  The NCL flexibility,
its reuse facility, multi-device support, application content and
presentation adaptability, and mainly, its intrinsic support for easily
defining spatio-temporal synchronization among media assets, including those
coming from viewer interactions, make NCL an outstanding solution for all
kinds of interactive DTV systems.

NCL is the declarative language of the Japanese-Brazilian DTV middleware
ISDB-T<sub>B</sub>[^1]
[^2], and also ITU-T Recommendation for IPTV services[^3].

NCL has a stricter separation between application content and structure.
NCL does not define any media content itself.  Instead, it defines the glue
that holds media together in multimedia presentations.  Thus, an NCL
document only defines how media objects are structured and related in time
and space.

As a *glue* language, NCL does not restrict or prescribe any
media-object content type.  Which media objects are supported depends on the
media players embedded in the NCL formatter (the NCL player).

Therefore, we can have perceptual content, like videos, images, audios, and
texts, as NCL media objects.  We can also have media objects with imperative
code content, like Lua code, ECMAScript code, Java code, etc.  In addition,
we can have media objects with declarative code content, like HTML-based
code, SVG code, X3D code, SMIL code, NCL code (yes, NCL applications embed
other NCL applications), etc.  Therefore, NCL does not substitute but embeds
other language's applications, relating all objects in time and space in a
multiple device distributed presentation.

## NCL Versions

The following processing instructions must be written in an NCL document. They identify NCL applications and the NCL version to which the document conforms.

```xml
<?xml version="1.0" encoding="ISO-8859-1"?>
<ncl id="any string" xmlns="http://www.ncl.org.br/NCL3.0/EDTVProfile">
```

A specific version is specified in the URI path, where the version number `x.y` is written immediately after `/NCL`.

The version number of an NCL document specification consists of a major number and a minor number, separated by a dot. The numbers are represented as decimal character strings with leading zeros suppressed. The initial standard version number is `3.0`.

New NCL versions shall be released in accordance with the following versioning policy. If NCL players that conform to older versions can still receive a document based on the revised specification (due to error corrections, operational reasons, or the addition of a new concise syntax notation ("syntax sugar") that can be translated at compile time to the old one), the new version of NCL shall be released with the minor number updated. If NCL players that conform to older versions cannot receive a document based on the revised specifications, the major number must be updated.

| Version | Normative Reference | Standard Namespace URI | Key Highlights |
| :--- | :--- | :--- | :--- |
| **NCL 3.0** | ABNT NBR 15606-2 (2007 / 2011), ITU-T H.761 | `http://www.ncl.org.br/NCL3.0/EDTVProfile` | Baseline declarative DTV language for ISDB-Tb (EDTV/BDTV profiles), spatio-temporal synchronization, causal connectors, adaptive rules, live editing commands, and NCLua scripting. |
| **NCL 3.1** | ABNT NBR 15606-2 (2018 / 2020) | `http://www.ncl.org.br/NCL3.1/EDTVProfile` | Backward-compatible extensions for Ginga Profile D / TV 2.5, enhanced media properties, HTML5 media object embedding, and tighter integration with Ginga-CC-WebServices. |
| **NCL 4.0** | ABNT NBR 15606-2:2023 | `http://www.ncl.org.br/NCL4.0/EDTVProfile` | Modernized NCL specification aligning declarative multimedia synchronization with TV 2.5 and TV 3.0 receivers, updated media and device profiles, multi-device presentation refinements, and extended NCLua/WebServices interoperability. |

## NCL Handbook Reference

The NCL element reference pages in this section (starting with [&lt;media&gt;](handbook/media.md)) adapt the *NCL Handbook* quick reference manual by Luiz Fernando Gomes Soares and Guilherme F. Lima (Department of Informatics, PUC-Rio, No. 18/13, ISSN 0103-9741), paired with live interactive Ginga Playground examples.

## PUC-Rio Seminal Reports

These are seminal texts written by Luiz Fernando about the NCL and NCM.

- Luiz Fernando Gomes Soares.  
    **[Introduction to DTV and to Ginga-NCL](/assets/pdf/Introduction%20to%20DTV%20and%20to%20Ginga-NCL.pdf)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio.

- Luiz Fernando Gomes Soares.  
    **[Part 11 – Declarative Hypermedia Objects in NCL: Nesting Objects with NCL Code in NCL Documents](/assets/pdf/Part%2011%20-%20NCL3.0-DO.pdf)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2009.

- Luiz Fernando Gomes Soares.  
    **[Part 12 – Support to Multiple Exhibition Devices](/assets/pdf/Part%2012%20-%20NCL3.0-MD.pdf)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2009.

- Luiz Fernando Gomes Soares.  
    **[Part 13 - Ginga-NCL Implementors Guide v1.0](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2009.

- Luiz Fernando Gomes Soares, Francisco Sant'Anna, Renato Cerqueira.  
    **[Part 10 – Imperative Objects in NCL: The NCLua Scripting Language](/assets/pdf/Part%2010%20-%20NCL3.0-IO.pdf)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2008.

- Luiz Fernando Gomes Soares, Rogério Ferreira Rodrigues.  
    **[Part 8 – NCL (Nested Context Language) Digital TV Profiles](/assets/pdf/Part%208%20-%20NCL3.0-DTV_0.pdf)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2006.

- Luiz Fernando Gomes Soares, Rogério Ferreira Rodrigues, Romualdo Monteiro Resende Costa, Marcio Ferreira Moreno.  
    **[Part 9 – NCL Live Editing Commands](/assets/pdf/Part%209%20-%20NCL3.0-EC.pdf)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2006.

- Luiz Fernando Gomes Soares, Rogério Ferreira Rodrigues.  
    **[Nested Context Model 3.0. Part 1 – NCM Core](/assets/pdf/Part1%20-%20NCM%203.0.pdf)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2005.

- M.T. Medina, C.C. Ribeiro, Luiz Fernando Gomes Soares.  
    **[Automatic Scheduling of Hypermedia Documents with Elastic Times](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2001.

- Rogério Ferreira Rodrigues, Bruno Bachelet, Philippe Mahey, Luiz Fernando Gomes Soares.  
    **[Elastic Time Computations for Hypermedia Documents](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2001.

- Débora Christina Muchaluat Saade, Sérgio Colcher, Luiz Fernando Gomes Soares.  
    **[Relações de Sincronização Espaço-Temporal Hipermídia Também Merecem Status de Primeira Classe](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2001.

- M.F. Felix, Edward Hermann Haeusler, Luiz Fernando Gomes Soares.  
    **[Validating Hypermedia Documents: a Timed Automata Approach](https://bib-di.inf.puc-rio.br/techreports/)** (PDF).  
    Monografias em Ciência da Computação, Departamento de Informática, PUC-Rio, 2001.

[^1]: Associação Brasileira de Normas Técnicas.  NBR 15606-2.  Digital terrestrial television -- Data coding and transmission specification for digital broadcasting -- Part 2: Ginga-NCL for fixed and mobile receivers -- XML application language for application coding. 2<sup>nd</sup> Edition. May, 2011. Available at https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/english/
[^2]: Associação Brasileira de Normas Técnicas. NBR 15606-5.  Digital terrestrial television -- Data coding and transmission specification for digital broadcasting -- Part 5: Ginga-NCL for portable receivers -- XML application language for application coding. 2<sup>nd</sup> Edition. May, 2011. Available at https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/english/
[^3]: ITU-T Recommendation H.761. Nested Context Language (NCL) and Ginga-NCL for IPTV Services.  Geneva, April, 2009.  Available at http://www.itu.int/rec/T-REC-H.761
