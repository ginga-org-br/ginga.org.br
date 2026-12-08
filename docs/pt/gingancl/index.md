---
title: Sobre o Ginga-NCL
description: Visão geral do Ginga-NCL, ambiente de apresentação declarativa em Nested Context Language (NCL) para TV Digital ISDB-Tb e TV 3.0, incluindo versões 3.0 a 4.0 e relatórios da PUC-Rio.
---

# Ginga-NCL

Explore os exemplos de Ginga-NCL abaixo:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Exemplos do Ginga Playground">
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

Ginga-NCL é o subsistema [Ginga](http://www.ginga.org.br/) desenvolvido pela [PUC-Rio](http://www.puc-rio.br/) que visa prover uma infraestrutura de apresentação para aplicações declarativas escritas na linguagem NCL (Nested Context Language). [NCL](http://www.ncl.org.br/) é uma linguagem de aplicação XML com facilidades para a especificação de aspectos de interatividade, sincronismo espaço-temporal entre objetos de mídia, adaptabilidade, suporte a múltiplos dispositivos e suporte à produção ao vivo de programas interativos não-lineares.

## O que é NCL?

NCL é o acrônimo para *Nested Context Language*.

NCL é uma linguagem declarativa (uma aplicação XML) especificada de forma modular, com o objetivo de combinar seus módulos em perfis de linguagem.

Entre os perfis NCL estão aqueles voltados ao domínio de TV Digital (DTV). A flexibilidade da NCL, sua facilidade de reutilização, o suporte a múltiplos dispositivos, a adaptabilidade de conteúdo e apresentação e, principalmente, seu suporte intrínseco para definir a sincronização espaço-temporal entre objetos de mídia (incluindo os originados das interações do telespectador) fazem da NCL uma excelente solução para todos os tipos de sistemas interativos de TV Digital.

NCL é a linguagem declarativa do middleware nipo-brasileiro de TV digital ISDB-T<sub>B</sub>[^1][^2], e também Recomendação ITU-T para serviços de IPTV[^3].

A NCL adota uma separação estrita entre o conteúdo e a estrutura da aplicação. A NCL não define nenhum conteúdo de mídia por si só: em vez disso, define a cola que mantém as mídias integradas em apresentações multimídia. Assim, um documento NCL define apenas como os objetos de mídia são estruturados e relacionados no tempo e no espaço.

Como uma linguagem *cola*, a NCL não restringe nem prescreve qualquer tipo de conteúdo de objeto de mídia. Quais objetos de mídia são suportados depende dos reprodutores de mídia incorporados ao formatador NCL (o exibidor NCL).

Portanto, podemos ter conteúdos perceptivos, como vídeos, imagens, áudios e textos, como objetos de mídia NCL. Também podemos ter objetos de mídia com código imperativo, como Lua, ECMAScript, Java, entre outros. Além disso, podemos ter objetos de mídia com código declarativo, como HTML, SVG, X3D, SMIL e a própria NCL (aplicações NCL podem incorporar outras aplicações NCL). Dessa forma, a NCL não substitui outras linguagens, mas as incorpora, relacionando todos os objetos no tempo e no espaço em uma apresentação distribuída em múltiplos dispositivos.

## Versões NCL

As instruções de processamento a seguir devem ser declaradas em um documento NCL. Elas identificam a aplicação NCL e a versão da linguagem com a qual o documento está em conformidade.

```xml
<?xml version="1.0" encoding="ISO-8859-1"?>
<ncl id="any string" xmlns="http://www.ncl.org.br/NCL3.0/EDTVProfile">
```

Uma versão específica é indicada no caminho da URI, onde o número da versão `x.y` é escrito imediatamente após `/NCL`.

O número de versão de uma especificação de documento NCL consiste em um número principal (*major*) e um número secundário (*minor*), separados por um ponto. Os números são representados como cadeias de caracteres decimais sem zeros à esquerda. O número inicial da versão padronizada é `3.0`.

Novas versões da NCL seguem a seguinte política de versionamento: se exibidores NCL compatíveis com versões anteriores ainda puderem processar um documento baseado na especificação revisada (devido a correções de erros, razões operacionais ou adição de uma notação de sintaxe concisa, ou "açúcar sintático", traduzível em tempo de compilação para a versão anterior), a nova versão atualiza o número secundário. Caso exibidores antigos não possam processar documentos baseados na nova especificação, o número principal deve ser atualizado.

| Versão | Referência Normativa | URI de Namespace Padrão | Principais Destaques |
| :--- | :--- | :--- | :--- |
| **NCL 3.0** | ABNT NBR 15606-2 (2007 / 2011), ITU-T H.761 | `http://www.ncl.org.br/NCL3.0/EDTVProfile` | Linguagem declarativa base do ISDB-Tb (perfis EDTV/BDTV), sincronismo espaço-temporal, conectores causais, regras adaptativas, comandos de edição ao vivo e scripts NCLua. |
| **NCL 3.1** | ABNT NBR 15606-2 (2018 / 2020) | `http://www.ncl.org.br/NCL3.1/EDTVProfile` | Extensões retrocompatíveis para o Perfil D do Ginga / TV 2.5, propriedades de mídia aprimoradas, incorporação de objetos HTML5 e integração estreita com Ginga-CC-WebServices. |
| **NCL 4.0** | ABNT NBR 15606-2:2023 | `http://www.ncl.org.br/NCL4.0/EDTVProfile` | Especificação modernizada que alinha o sincronismo multimídia declarativo aos receptores de TV 2.5 e TV 3.0, com perfis de mídia e dispositivos atualizados, refinamentos multidispositivo e interoperabilidade ampliada com NCLua e WebServices. |

## Referência do Manual NCL

As páginas de referência dos elementos NCL nesta seção (começando por [&lt;media&gt;](handbook/media.md)) adaptam o manual rápido *NCL Handbook* de Luiz Fernando Gomes Soares e Guilherme F. Lima (Departamento de Informática, PUC-Rio, Nº 18/13, ISSN 0103-9741), acompanhadas de exemplos interativos no Ginga Playground.

## Relatórios PUC-Rio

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

[^1]: Associação Brasileira de Normas Técnicas.  NBR 15606-2.  TV digital terrestre -- Codificação de dados e especificações de transmissão para radiodifusão digital -- Parte 2: Ginga-NCL para receptores fixos e móveis -- Linguagem XML de aplicação para codificação de aplicações. 2ª Edição. Maio, 2011. Disponível em https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/portugues/
[^2]: Associação Brasileira de Normas Técnicas. NBR 15606-5.  TV digital terrestre -- Codificação de dados e especificações de transmissão para radiodifusão digital -- Parte 5: Ginga-NCL para receptores portáteis -- Linguagem XML de aplicação para codificação de aplicações. 2ª Edição. Maio, 2011. Disponível em https://forumsbtvd.org.br/legislacao-e-normas-tecnicas/normas-tecnicas-da-tv-digital/portugues/
[^3]: Recomendação ITU-T H.761. Nested Context Language (NCL) e Ginga-NCL para Serviços IPTV.  Genebra, Abril, 2009.  Disponível em http://www.itu.int/rec/T-REC-H.761
