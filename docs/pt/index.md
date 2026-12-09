---
title: Ginga
description: O Ginga é a especificação aberta de middleware do Sistema Brasileiro de TV Digital (SBTVD) e da TV 3.0, padronizada pela ABNT e recomendada pela ITU-T.
---

# Ginga

Este portal é conduzido e mantido por [pesquisadores da academia](community/universities.md) que trabalham com Ginga. As normas e documentos normativos oficiais são publicados pelo SBTVD e pela ITU-T (veja [Normas](standards.md)).

Ginga® é a especificação aberta de middleware do Sistema Nipo-Brasileiro de TV Digital (ISDB-TB / SBTVD), da TV 3.0 e da Recomendação ITU-T para serviços IPTV, padronizada pela ABNT e desenvolvida pela academia. Como ilustrado no diagrama abaixo, a camada de codificação de aplicações Ginga na TV 3.0 integra o Núcleo Comum Ginga (Ginga Common Core), serviços específicos do Ginga ([Ginga-NCL](gingancl/index.md) e [Ginga-HTML5](gingahtml5/index.md)) e o Ginga CC WebServices para oferecer aplicações interativas em clientes locais associados, aplicações independentes de Smart TV e dispositivos externos.

![](/assets/tv30-ginga-architecture.svg){ style="display: block; margin: 0 auto; max-width: 760px; width: 100%; background-color: #ffffff; padding: 0.5rem; border-radius: 10px;" }

*Arquitetura da camada de codificação de aplicações Ginga para TV 3.0, adaptada de Marcelo F. Moreno et al., "[R&D Progress on TV 3.0 Application Coding Layer](https://www.set.org.br/ijbe/ed9/artigo1.pdf)", SET International Journal of Broadcast Engineering, Vol. 9, 2023 ([fonte Excalidraw](https://github.com/ginga-org-br/ginga.org.br/blob/main/docs/assets/tv30-ginga-architecture.excalidraw)).*

## Subsistemas

<div class="grid cards" markdown>

- __Ginga-NCL__

    O subsistema declarativo do Ginga, responsável pela execução de aplicações NCL.

    [:octicons-arrow-right-24: Saiba mais](gingancl/index.md)

- __Ginga-HTML5__

    O subsistema procedimental do Ginga baseado em tecnologias HTML5.

    [:octicons-arrow-right-24: Saiba mais](gingahtml5/index.md)

- __Ginga-CC-WebServices__

    O subsistema de integração de Web Services do Ginga Common Core, definindo um conjunto comum de serviços REST e WebSocket para aplicações de TV digital interativa em diferentes plataformas receptoras.

- __Ginga-J__

    O subsistema procedimental descontinuado do Ginga baseado em Java.

    [:octicons-arrow-right-24: Saiba mais](https://www.oracle.com/java/technologies/javatv.html)

</div>

## Por que o nome Ginga?

_Ginga_ é uma qualidade, quase indefinível, de movimento e atitude que nós brasileiros possuímos e que é evidente em tudo o que fazemos. A forma como caminhamos, falamos, dançamos e nos relacionamos com tudo em nossas vidas.

![](/assets/ginga.gif){ style="display: block; margin: 0 auto;" }

A _ginga_ é um movimento fundamental da capoeira, nossa forma de luta por liberdade e igualdade.  

O nome __Ginga__ foi escolhido em reconhecimento à cultura, arte e contínua luta por liberdade e igualdade do povo brasileiro.

Essa mesma luta esteve presente no processo de desenvolvimento do __Ginga__, tanto nos vários anos de trabalho árduo na PUC-Rio e na UFPB, quanto recentemente, quando foram rompidas várias barreiras para torná-lo a única inovação brasileira a compor o Sistema Nipo-Brasileiro de TV Digital.  

