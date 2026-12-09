---
title: Referencia de Scripting y APIs NCLua
description: Documentación completa de NCLua (ABNT NBR 15606-2 y UIT-T H.761), cubriendo la visión general, módulos event, canvas y settings, y tutorial paso a paso.
---

# NCLua

**NCLua** es el entorno estandarizado de scripting procedimental en Lua de Ginga-NCL, definido en **ABNT NBR 15606-2** y **UIT-T H.761**. Permite incorporar lógica imperativa, gráficos 2D personalizados, comunicación de red y gestión interactiva de estado dentro de presentaciones declarativas NCL.

## Ejemplos Interactivos

Explore los ejemplos interactivos de NCLua a continuación en Ginga Playground:

<div class="ginga-playground-container">

<nav class="ginga-playground-tabs" role="tablist" aria-label="Ejemplos NCLua de Ginga Playground">
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="true" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_nclua.ncl'}">media_nclua.ncl</button>
  <button type="button" class="ginga-playground-tab" role="tab" aria-selected="false" data-playground-src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/lua_canvas.ncl'}">lua_canvas.ncl</button>
</nav>

<iframe
  class="ginga-playground"
  src="/gingaf/playground/?config={controls:'playOnly',app:'https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/ginga.org.br/media_nclua.ncl'}"
  loading="lazy"
  allow="autoplay; fullscreen">
</iframe>

</div>

## Declaración de NCLua en NCL

Un script NCLua se declara como un objeto [&lt;media&gt;](../handbook/media.md) que referencia un archivo `.lua` (`type="application/x-ginga-NCLua"`). La comunicación con el documento NCL contenedor se realiza mediante anclas [&lt;area&gt;](../handbook/area.md) (eventos de presentación) y nodos [&lt;property&gt;](../handbook/property.md) (eventos de atribución).

```xml
<ncl>
  <head>
    <regionBase>
      <region id="rgLua" left="5%" top="70%" width="90%" height="22%" zIndex="2"/>
    </regionBase>
    <descriptorBase>
      <descriptor id="dLua" region="rgLua"/>
    </descriptorBase>
  </head>
  <body>
    <port id="pEntry" component="mScript"/>
    <media id="mScript" src="app.lua" type="application/x-ginga-NCLua" descriptor="dLua">
      <area id="aReady"/>
      <property name="score" value="0"/>
    </media>
  </body>
</ncl>
```

Cuando el formateador NCL inicia `mScript`, el entorno NCLua carga `app.lua`, inicializa los módulos globales `canvas`, `event`, `persistent` y `settings`, y comienza a despachar eventos a los manejadores Lua registrados.

## Características de la API

Un rasgo común de los módulos de NCLua es el minimalismo: en lugar de imponer un framework rígido o abarcar cada caso de uso de alto nivel, exponen primitivas directas de bajo nivel:

- No ata el desarrollo de aplicaciones a un único paradigma que puede quedar obsoleto con la evolución del estándar y del mercado.
- La definición es pequeña, sucinta y fácil de comprender (alrededor de 30 funciones y tipos).
- La implementación mantiene un mapeo casi 1:1 con el middleware, reduciendo margen para comportamientos no estandarizados.
- Fomenta el desarrollo de *frameworks* y *game engines* portables construidos sobre la misma API.
- Permite desarrollar nuevos reproductores (*players*) y aplicaciones portables entre receptores (*set-top boxes*).

## La Tabla `settings`

La tabla global `settings` proporciona acceso directo desde Lua a las propiedades reservadas de entorno declaradas en nodos `application/x-ginga-settings` (véase [&lt;property&gt;](../handbook/property.md)).

| Espacio de Nombres | Ejemplos de Propiedades | Descripción |
| :--- | :--- | :--- |
| `system.*` | `system.language`, `system.caption`, `system.subtitle`, `system.screenSize`, `system.returnBitRate`, `system.GingaNCL.version` | Capacidades de solo lectura del receptor, geometría de pantalla, accesibilidad y versión del entorno de ejecución. |
| `service.*` | `service.currentFocus`, `service.currentKeyMaster` | Índice de foco interactivo actual y nodo maestro de teclado (*key master*) que recibe los eventos del control remoto. |
| `user.*` | `user.age`, `user.location`, `user.genre` | Propiedades del perfil del espectador configuradas en el receptor (sujetas a permisos de privacidad). |
| `channel.*` | `channel.keyCapture`, `channel.virtualKeyboard` | Ajustes de interacción a nivel de canal que determinan qué grupos de teclas del control remoto captura la aplicación. |
| `default.*` | `default.focusBorderColor`, `default.focusBorderWidth`, `default.selBorderColor` | Estilos visuales predeterminados para nodos interactivos enfocados o seleccionados. |

```lua
local lang = settings.system.language or 'es'
local currentFocus = settings.service.currentFocus
```

## Documentación de Lua

Recursos recomendados para estudiar el lenguaje Lua en paralelo con NCLua:

- **[Manual de Referencia de Lua 5.1](https://www.lua.org/manual/5.1/)**: Referencia oficial del lenguaje que describe tipos básicos, expresiones, estructuras de control, biblioteca estándar, entornos de ejecución y corrutinas.
- **[Libro Programming in Lua (PiL)](https://www.lua.org/pil/)**: Escrito por Roberto Ierusalimschy, creador de Lua, combina amplitud con un enfoque didáctico recomendado para todos los niveles.
- **[Lua Wiki](http://lua-users.org/wiki/)**: Repositorio colaborativo mantenido por la comunidad de usuarios de Lua.
- **[Lista de Correo de Lua (lua-l)](https://www.lua.org/lua-l.html)**: Lista de discusión oficial en inglés con participación activa de los principales expertos del lenguaje.

## Referencias

- Luiz Fernando Gomes Soares, Marcelo Ferreira Moreno y Francisco Sant'Anna. [Relating declarative hypermedia objects and imperative objects through the NCL glue language](https://dl.acm.org/doi/10.1145/1600193.1600243). *Proceedings of the 9th ACM Symposium on Document Engineering* (DocEng '09), 2009.
