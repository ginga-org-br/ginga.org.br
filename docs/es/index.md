---
title: Ginga
description: Ginga es la especificación abierta de middleware del Sistema Brasileño de TV Digital (SBTVD) y de la TV 3.0, estandarizada por ABNT y recomendada por la ITU-T.
---

# Ginga

Este portal es liderado y mantenido por [investigadores académicos](community/universities.md) que trabajan con Ginga. Las normas y documentos normativos oficiales son publicados por SBTVD y la ITU-T (véase [Normas](standards.md)).

Ginga® es la especificación abierta de middleware del Sistema Nipo-Brasileño de TV Digital (ISDB-TB / SBTVD), de la TV 3.0 y de la Recomendación ITU-T para servicios de IPTV, estandarizada por ABNT y desarrollada por la academia. Como se ilustra en el diagrama siguiente, la capa de codificación de aplicaciones Ginga en TV 3.0 combina el Núcleo Común Ginga (Ginga Common Core), servicios específicos de Ginga ([Ginga-NCL](gingancl/index.md) y [Ginga-HTML5](gingahtml5/index.md)) y Ginga CC WebServices para ejecutar aplicaciones interactivas en clientes locales asociados, aplicaciones independientes de Smart TV y dispositivos inteligentes externos.

![](/assets/tv30-ginga-architecture.svg){ style="display: block; margin: 0 auto; max-width: 760px; width: 100%; background-color: #ffffff; padding: 0.5rem; border-radius: 10px;" }

*Arquitectura de la capa de codificación de aplicaciones Ginga para TV 3.0, adaptada de Marcelo F. Moreno et al., "[R&D Progress on TV 3.0 Application Coding Layer](https://www.set.org.br/ijbe/ed9/artigo1.pdf)", SET International Journal of Broadcast Engineering, Vol. 9, 2023 ([fuente Excalidraw](https://github.com/ginga-org-br/ginga.org.br/blob/main/docs/assets/tv30-ginga-architecture.excalidraw)).*

## Subsistemas

<div class="grid cards" markdown>

- __Ginga-NCL__

    El subsistema declarativo de Ginga, responsable de la ejecución de aplicaciones NCL.

    [:octicons-arrow-right-24: Más información](gingancl/index.md)

- __Ginga-HTML5__

    El subsistema procedimental de Ginga basado en tecnologías HTML5.

    [:octicons-arrow-right-24: Más información](gingahtml5/index.md)

- __Ginga-CC-WebServices__

    El subsistema de integración de servicios web de Ginga Common Core, que define servicios REST y WebSocket comunes para aplicaciones de televisión digital interactiva en distintas plataformas receptoras.

- __Ginga-J__

    El subsistema procedimental obsoleto de Ginga basado en Java.

    [:octicons-arrow-right-24: Más información](https://www.oracle.com/java/technologies/javatv.html)

</div>

## ¿Por qué el nombre Ginga?

_Ginga_ es una cualidad, casi indefinible, de movimiento y actitud que poseen los brasileños y que es evidente en todo lo que hacen. La forma en la que caminan, hablan, bailan y se relacionan con todo en sus vidas.

![](/assets/ginga.gif){ style="display: block; margin: 0 auto;" }

La _ginga_ es un movimiento fundamental de la _capoeira_, una forma de lucha por la libertad y la igualdad.

El nombre __Ginga__ fue escogido en reconocimiento a la cultura, el arte y la continua lucha por la libertad y la igualdad del pueblo brasileño.

Esa misma lucha estuvo presente en el proceso de desarrollo de __Ginga__, tanto en los varios años de arduo trabajo en la PUC-Rio y en la UFPB, cuanto recientemente, cuando rompimos varias barreras para tornarlo la única innovación brasileña que compone el Sistema Nipo-Brasileño de TV Digital.  

