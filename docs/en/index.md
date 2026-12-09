---
title: Ginga
description: Ginga is the open-source middleware specification for the Brazilian Digital TV System (SBTVD) and TV 3.0, standardized by ABNT and recommended by ITU-T.
---

# Ginga

This portal is led and maintained by [academic researchers](community/universities.md) working with Ginga. Official standards and normative documents are published by SBTVD and ITU-T (see [Standards](standards.md)).

Ginga® is the open-source middleware specification for the Japanese-Brazilian Digital TV System (ISDB-TB / SBTVD), TV 3.0, and the ITU-T Recommendation for IPTV services, standardized by ABNT and developed by academia. As illustrated in the diagram below, the TV 3.0 Ginga application coding layer combines the Ginga Common Core, Ginga-specific services ([Ginga-NCL](gingancl/index.md) and [Ginga-HTML5](gingahtml5/index.md)), and Ginga CC WebServices to deliver interactive applications across associated local clients, stand-alone Smart TV apps, and external smart devices.

![](/assets/tv30-ginga-architecture.svg){ style="display: block; margin: 0 auto; max-width: 760px; width: 100%; background-color: #ffffff; padding: 0.5rem; border-radius: 10px;" }

*TV 3.0 Ginga application coding layer architecture, adapted from Marcelo F. Moreno et al., "[R&D Progress on TV 3.0 Application Coding Layer](https://www.set.org.br/ijbe/ed9/artigo1.pdf)", SET International Journal of Broadcast Engineering, Vol. 9, 2023 ([Excalidraw source](https://github.com/ginga-org-br/ginga.org.br/blob/main/docs/assets/tv30-ginga-architecture.excalidraw)).*

## Subsystems

<div class="grid cards" markdown>

- __Ginga-NCL__

    The declarative subsystem of Ginga, executing Nested Context Language (NCL) applications.

    [:octicons-arrow-right-24: Learn more](gingancl/index.md)

- __Ginga-HTML5__

    The procedural subsystem of Ginga based on HTML5 technologies.

    [:octicons-arrow-right-24: Learn more](gingahtml5/index.md)

- __Ginga-CC-WebServices__

    The Ginga Common Core Web Services integration subsystem, establishing standardized REST and WebSocket services for interactive TV applications across compliant receiver platforms.

- __Ginga-J__

    The deprecated procedural subsystem of Ginga based on Java.

    [:octicons-arrow-right-24: Learn more](https://www.oracle.com/java/technologies/javatv.html)

</div>

## Why the name Ginga?

_Ginga_ is an almost indefinable, mystical quality of movement and attitude possessed by Brazilians and evident in everything they do. The way they walk, talk, dance and approach everything in their lives.

![](/assets/ginga.gif){ style="display: block; margin: 0 auto;" }

The _ginga_ (literally: rocking back and forth; to swing) is the fundamental movement in capoeira.

The name __Ginga__ was chosen for the middleware in recognition of the culture, art, and constant fight for freedom and equality of the Brazilian people.  
